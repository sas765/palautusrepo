class Sovelluslogiikka:
    def __init__(self, arvo=0):
        self._arvo = arvo
        self._arvot = [0]
        self._arvot.append(self._arvo)

    def miinus(self, operandi):
        self._arvot.append(self._arvo)
        self._arvo = self._arvo - operandi

    def plus(self, operandi):
        self._arvot.append(self._arvo)
        self._arvo = self._arvo + operandi

    def nollaa(self, operandi):
        self._arvot.append(self._arvo)
        self._arvo = 0

    def aseta_arvo(self, arvo):
        self._arvot.append(self._arvo)
        self._arvo = arvo

    def kumoa(self, operandi):
        self._arvo = self._arvot.pop()
        if len(self._arvot) == 0:
            self._arvot.append(0)

    def arvo(self):
        return self._arvo
