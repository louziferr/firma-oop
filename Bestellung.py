import Kunde
from Artikel import Artikel

class Bestellung:
    __neue_id = 0

    def __init__(self):
        self.__id = Bestellung.__neue_id
        Bestellung.__neue_id += 1

        self.__kunde = None
        self.__artikel = []

    @property
    def kunde(self):
        return self.__kunde

    @kunde.setter
    def kunde(self, kunde: Kunde):
        self.__kunde = kunde

    @property
    def id(self):
        return self.__id
    
    @property
    def artikel(self):
        return self.__artikel
    
    def neuer_artikel(self, artikel: Artikel):
        self.__artikel.append(artikel)

    def __str__(self):
        bestellungen = ''
        for item in self.__artikel:
            bestellungen += f'{item.name} ({item.preis})\n'
        return f'Kunde: {self.__kunde},\nBestellung:\n{bestellungen}'

if __name__ == "__main__":
    bestellung1 = Bestellung()

    artikel1 = Artikel("Surfboard", 399.99)
    artikel2 = Artikel("Shorts", 39.99)
    artikel3 = Artikel("Ball", 29.99)

    bestellung1.neuer_artikel(artikel1)
    bestellung1.neuer_artikel(artikel2)
    bestellung1.neuer_artikel(artikel3)

    print(bestellung1)