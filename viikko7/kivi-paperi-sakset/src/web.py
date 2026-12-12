"""Web-käyttöliittymä kivi-paperi-sakset-pelille."""

import json
from contextlib import redirect_stdout
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import StringIO
from pathlib import Path
from uuid import uuid4

from kivipaperisakset import KiviPaperiSakset
from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tuomari import Tuomari


HTML_PATH = Path(__file__).with_name("index.html")
PELIT = {
    "pvp": (KPSPelaajaVsPelaaja, "Ihminen vastaan ihminen"),
    "ai": (KPSTekoaly, "Ihminen vastaan tekoäly"),
    "smart-ai": (KPSParempiTekoaly, "Ihminen vastaan parannettu tekoäly"),
}
SIIRROT = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}


class WebPalvelin(HTTPServer):
    """Pitää selainistuntojen pelit palvelimen muistissa."""

    def __init__(self, osoite):
        super().__init__(osoite, WebKasittelija)
        self.pelit = {}


class WebKasittelija(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self._laheta(200, HTML_PATH.read_bytes(), "text/html; charset=utf-8")
            return

        if self.path == "/api/state":
            self._laheta_json(200, self._tila())
            return

        self._laheta_json(404, {"error": "Sivua ei löytynyt."})

    def do_POST(self):
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            if self.path == "/api/start":
                tila = self._aloita(data.get("mode"), data.get("target", KiviPaperiSakset.VOITTOON_TARVITTAVAT_PISTEET))
            elif self.path == "/api/move":
                tila = self._pelaa(data.get("move"), data.get("opponent_move"))
            else:
                self._laheta_json(404, {"error": "Sivua ei löytynyt."})
                return
        except (ValueError, TypeError, json.JSONDecodeError) as virhe:
            self._laheta_json(400, {"error": str(virhe) or "Virheellinen pyyntö."})
            return

        self._laheta_json(200, tila)

    def _istunto(self):
        if hasattr(self, "istunto"):
            return self.istunto

        evaste = SimpleCookie(self.headers.get("Cookie", ""))
        tunniste = evaste.get("peli-istunto")
        if tunniste:
            self.istunto = tunniste.value
            return self.istunto

        self.istunto = str(uuid4())
        self.uusi_evaste = self.istunto
        return self.istunto

    def _aloita(self, pelimuoto, voittoraja):
        if pelimuoto not in PELIT:
            raise ValueError("Valitse jokin pelimuodoista.")
        if type(voittoraja) is not int or voittoraja < 1:
            raise ValueError("Voittorajan pitää olla positiivinen kokonaisluku.")

        peliluokka, nimi = PELIT[pelimuoto]
        self.server.pelit[self._istunto()] = {
            "mode": pelimuoto,
            "name": nimi,
            "game": peliluokka(voittoraja),
            "target": voittoraja,
            "referee": Tuomari(),
            "history": [],
        }
        return self._tila()

    def _pelaa(self, siirto, vastustajan_siirto):
        peli = self.server.pelit.get(self._istunto())
        if not peli:
            raise ValueError("Aloita uusi peli ennen siirtoa.")
        if self._voittaja(peli["referee"], peli["target"]):
            raise ValueError("Peli on jo päättynyt. Aloita uusi peli jatkaaksesi.")
        if siirto not in SIIRROT:
            raise ValueError("Valitse kivi, paperi tai sakset.")

        if peli["mode"] == "pvp":
            if vastustajan_siirto not in SIIRROT:
                raise ValueError("Valitse myös toisen pelaajan siirto.")
            tietokoneen_siirto = vastustajan_siirto
        else:
            with redirect_stdout(StringIO()):
                tietokoneen_siirto = peli["game"]._toisen_siirto(siirto)

        peli["referee"].kirjaa_siirto(siirto, tietokoneen_siirto)

        peli["history"].insert(0, {
            "player": siirto,
            "opponent": tietokoneen_siirto,
            "result": self._kierroksen_tulos(siirto, tietokoneen_siirto),
        })
        voittaja = self._voittaja(peli["referee"], peli["target"])
        if voittaja:
            peli["winner"] = voittaja
        return self._tila()

    def _tila(self):
        peli = self.server.pelit.get(self._istunto())
        if not peli:
            return {"started": False}

        tuomari = peli["referee"]
        return {
            "started": True,
            "mode": peli["mode"],
            "name": peli["name"],
            "player_score": tuomari.ekan_pisteet,
            "opponent_score": tuomari.tokan_pisteet,
            "draws": tuomari.tasapelit,
            "target": peli["target"],
            "winner": peli.get("winner"),
            "history": peli["history"][:8],
        }

    @staticmethod
    def _voittaja(tuomari, voittoraja):
        if tuomari.ekan_pisteet >= voittoraja:
            return "Sinä"
        if tuomari.tokan_pisteet >= voittoraja:
            return "Vastustaja"
        return None

    @staticmethod
    def _kierroksen_tulos(eka, toka):
        if eka == toka:
            return "Tasapeli"
        if (eka, toka) in (("k", "s"), ("s", "p"), ("p", "k")):
            return "Voitit kierroksen"
        return "Vastustaja voitti kierroksen"

    def _laheta_json(self, status, data):
        self._laheta(status, json.dumps(data, ensure_ascii=False).encode(), "application/json; charset=utf-8")

    def _laheta(self, status, sisalto, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(sisalto)))
        self.send_header("Cache-Control", "no-store")
        if hasattr(self, "uusi_evaste"):
            self.send_header("Set-Cookie", f"peli-istunto={self.uusi_evaste}; Path=/; HttpOnly; SameSite=Lax")
            del self.uusi_evaste
        self.end_headers()
        self.wfile.write(sisalto)

    def log_message(self, format, *args):
        """Pidä palvelimen tulosteet rauhallisina."""


def kaynnista(osoite="127.0.0.1", portti=8000):
    """Käynnistä selainkäyttöliittymän palvelin."""
    palvelin = WebPalvelin((osoite, portti))
    print(f"Kivi-paperi-sakset: http://{osoite}:{portti}")
    try:
        palvelin.serve_forever()
    except KeyboardInterrupt:
        print("\nPeli suljettu.")
    finally:
        palvelin.server_close()
