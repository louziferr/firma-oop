import Bestellung

class Kunde:
    __neue_id = 0

    def __init__(self, name):
        self.__id = Kunde.__neue_id
        Kunde.__neue_id += 1

        self.__name = name
        self.__bestellungen = []

    @property
    def id(self):
        return self.__id
    
    @property
    def name(self):
        return self.__name
    
    @property
    def bestellungen(self):
        return self.__bestellungen
    
    def neue_bestellung(self, bestellung: Bestellung):
        self.__bestellungen.append(bestellung)

    def __str__(self):
        return f'Kunde: {self.__name}\nBestellungen: {len(self.__bestellungen)}'

if __name__ == "__main__":
    from Artikel import Artikel
    from Bestellung import Bestellung

    bestellung1 = Bestellung()


    artikel1 = Artikel("Surfboard", 399.99)
    artikel2 = Artikel("Shorts", 39.99)
    artikel3 = Artikel("Ball", 29.99)

    bestellung1.neuer_artikel(artikel1)
    bestellung1.neuer_artikel(artikel2)
    bestellung1.neuer_artikel(artikel3)

    hermann = Kunde("Hermann")

    hermann.neue_bestellung(bestellung1)

    bestellung1.kunde = hermann

    print(hermann)