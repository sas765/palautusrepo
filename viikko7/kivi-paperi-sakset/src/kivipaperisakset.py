from tuomari import Tuomari


class KiviPaperiSakset:
    VOITTOON_TARVITTAVAT_PISTEET = 5

    def __init__(self, voittoraja=VOITTOON_TARVITTAVAT_PISTEET):
        if type(voittoraja) is not int or voittoraja < 3:
            raise ValueError("Voittorajan pitää olla vähintään 3 kokonaisvoittoa.")
        self._voittoraja = voittoraja

    @property
    def voittoraja(self):
        return self._voittoraja

    def pelaa(self):
        tuomari = Tuomari()
        voittaja = None

        ekan_siirto = self._ensimmaisen_siirto()
        if not self._onko_ok_siirto(ekan_siirto):
            return
        tokan_siirto = self.toisen_siirto(ekan_siirto)
        self._tulosta_toisen_siirto(tokan_siirto)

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
            tokan_siirto = self.toisen_siirto(ekan_siirto)
            self._tulosta_toisen_siirto(tokan_siirto)

        print("Kiitos!")
        print(tuomari)
        if voittaja:
            print(self._tulosta_voittaja(voittaja))

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def toisen_siirto(self, ensimmaisen_siirto):
        """Palauta vastustajan siirto käyttöliittymästä riippumatta."""
        return self._toisen_siirto(ensimmaisen_siirto)

    # Tämän metodin toteutus vaihtelee eri pelityypeissä.
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError("Aliluokan pitää toteuttaa vastustajan siirto")

    def _tulosta_toisen_siirto(self, siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
    
    def _tulosta_voittaja(self, voittaja):
        tulos = {"eka": "Ensimmäinen pelaaja voitti!",
                 "toka": "Toinen pelaaja voitti!"}
        return tulos[voittaja]
