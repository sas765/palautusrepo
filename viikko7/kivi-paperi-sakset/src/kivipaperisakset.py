from tuomari import Tuomari


class KiviPaperiSakset:
    VOITTOON_TARVITTAVAT_PISTEET = 5

    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        if not self._onko_ok_siirto(ekan_siirto):
            return
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while (
            self._onko_ok_siirto(ekan_siirto)
            and self._onko_ok_siirto(tokan_siirto)
            and self._peli_jatkuu(tuomari)
        ):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)
            if not self._peli_jatkuu(tuomari):
                break
            ekan_siirto = self._ensimmaisen_siirto()
            if not self._onko_ok_siirto(ekan_siirto):
                break
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)
        if tuomari.ekan_pisteet == self.VOITTOON_TARVITTAVAT_PISTEET:
            print("Ensimmäinen pelaaja voitti pelin!")
        elif tuomari.tokan_pisteet == self.VOITTOON_TARVITTAVAT_PISTEET:
            print("Toinen pelaaja voitti pelin!")

    def _peli_jatkuu(self, tuomari):
        return (
            tuomari.ekan_pisteet < self.VOITTOON_TARVITTAVAT_PISTEET
            and tuomari.tokan_pisteet < self.VOITTOON_TARVITTAVAT_PISTEET
        )

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
