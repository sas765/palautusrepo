from tekoaly import Tekoaly
from kivipaperisakset import KiviPaperiSakset


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, voittoraja=KiviPaperiSakset.VOITTOON_TARVITTAVAT_PISTEET):
        super().__init__(voittoraja)
        self.tekoaly = Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        siirto = self.tekoaly.anna_siirto()
        self.tekoaly.aseta_siirto(ensimmaisen_siirto)
        return siirto

    def _tulosta_toisen_siirto(self, siirto):
        print("Tietokone valitsi:", siirto)
