from tuomari import Tuomari


class KiviPaperiSakset:
    VOITTOON_TARVITTAVAT_PISTEET = 5

    def __init__(self, voittoraja=VOITTOON_TARVITTAVAT_PISTEET):
        self.voittoraja = voittoraja

    def pelaa(self):
        tuomari = Tuomari()
        voittaja = None

        ekan_siirto = self._ensimmaisen_siirto()
        if not self._onko_ok_siirto(ekan_siirto):
            return
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while (
            self._onko_ok_siirto(ekan_siirto)
            and self._onko_ok_siirto(tokan_siirto)
            and not tuomari.tarkista_voittaja(self.voittoraja)
        ):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)
            voittaja = tuomari.tarkista_voittaja(self.voittoraja)
            if voittaja:
                break
            ekan_siirto = self._ensimmaisen_siirto()
            if not self._onko_ok_siirto(ekan_siirto):
                break
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)
        if voittaja:
            print(self._tulosta_voittaja(voittaja))

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
    
    def _tulosta_voittaja(self, voittaja):
        tulos = {"eka": "Ensimmäinen pelaaja voitti!",
                 "toka": "Toinen pelaaja voitti!"}
        return tulos[voittaja]
