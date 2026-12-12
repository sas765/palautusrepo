
# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0
        self.pistetaulu = {(True, False): (0, 0, 1),
                           (False, True): (1, 0, 0),
                           (False, False): (0, 1, 0)}

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        tulos = (self._tasapeli(ekan_siirto, tokan_siirto), self._eka_voittaa(ekan_siirto, tokan_siirto))

        self.ekan_pisteet += self.pistetaulu[tulos][0]
        self.tokan_pisteet += self.pistetaulu[tulos][1]
        self.tasapelit += self.pistetaulu[tulos][2]

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        voitot = [("k", "s"), ("s", "p"), ("p", "k")]

        if (eka, toka) in voitot:
            return True

        return False

    def tarkista_voittaja(self, voittoraja):
        if self.ekan_pisteet >= voittoraja and self.ekan_pisteet >= self.tokan_pisteet + 2:
            return "eka"
        if self.tokan_pisteet >= voittoraja and self.tokan_pisteet >= self.ekan_pisteet + 2:
            return "toka"
        return None
