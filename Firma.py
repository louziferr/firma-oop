from Bestellung import Bestellung
from Kunde import Kunde
from Lager import Lager
from Artikel import Artikel

class Firma:

    def __init__(self, name):
        self.name = name
        self.__kunden = []
        self.__bestellungen = []
        self.__lager = Lager("Lager")
        self.__einnahmen = 0.0

    def neue_bestellung(self, bestellung: Bestellung):
        self.__bestellungen.append(bestellung)
        for item in bestellung.artikel:
            self.__einnahmen += self.__lager.verkaufe_artikel(item.id)

    def neuer_kunde(self, kunde: Kunde):
        self.__kunden.append(kunde)

    def neuer_lager_artikel(self, artikel):
        self.__lager.neuer_artikel(artikel)

    @property
    def kunden(self):
        return self.__kunden
    
    @property
    def bestellungen(self):
        return self.__bestellungen
    
    @property
    def lager(self):
        return self.__lager
    
    @property
    def einnahmen(self):
        return self.__einnahmen
    

if __name__ == "__main__":
    firma = Firma("Goodbuy Inc.")

    hermann = Kunde("Hermann")
    firma.neuer_kunde(hermann)

    artikel1 = Artikel("Surfboard", 399.99)
    artikel2 = Artikel("Shorts", 39.99)
    artikel3 = Artikel("Ball", 29.99)

    firma.neuer_lager_artikel(artikel1)
    firma.neuer_lager_artikel(artikel2)
    firma.neuer_lager_artikel(artikel3)
    
    bestellung = Bestellung()

    bestellung.neuer_artikel(artikel1)
    bestellung.neuer_artikel(artikel2)
    bestellung.neuer_artikel(artikel3)

    firma.neue_bestellung(bestellung)

    print(firma.einnahmen)