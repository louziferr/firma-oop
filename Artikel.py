class Artikel:
    __neue_id = 0

    def __init__(self, name, preis):
        self.__id = Artikel.__neue_id
        Artikel.__neue_id += 1

        self.__name = name
        self.__preis = preis

    @property
    def name(self):
        return self.__name
    
    @property
    def id(self):
        return self.__id
    
    @property
    def preis(self):
        return self.__preis
    
    def __str__(self):
        return f"{self.name} ({self.preis})"
    
if __name__ == "__main__":
    artikel1 = Artikel("Surfboard", 399.99)

    print(artikel1)