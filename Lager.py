import Artikel

class Lager:
    def __init__(self, name):
        self.__name = name
        self.__artikel = []
        self.__artikel_anzahl = {}

    @property
    def name(self):
        return self.__name
    
    @property
    def artikel(self):
        return self.__artikel
    
    def neuer_artikel(self, artikel: Artikel):
        self.__artikel.append(artikel)
        if artikel.id in self.__artikel_anzahl:
            self.__artikel_anzahl[artikel.id] += 1
        else:
            self.__artikel_anzahl[artikel.id] = 1
        
    def verkaufe_artikel(self, artikel_id, anzahl = 1):
        if self.__artikel_anzahl[artikel_id] >= anzahl:
            self.__artikel_anzahl[artikel_id] -= anzahl
        artikel = [item for item in self.__artikel if item.id == artikel_id]
        if len(artikel) >= 1:
            return artikel[0].preis * anzahl
        return 0
        