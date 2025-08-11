from Bestellung import Bestellung
from Kunde import Kunde
from Artikel import Artikel
from Firma import Firma

# Firma erstellen
firma = Firma("Goodbuy Inc.")

# Kunde erstellen
hermann = Kunde("Hermann")
firma.neuer_kunde(hermann)

# Artikel erstellen
artikel1 = Artikel("Surfboard", 399.99)
artikel2 = Artikel("Shorts", 39.99)
artikel3 = Artikel("Ball", 29.99)

# Artikel zum Lager hinzufügen
firma.neuer_lager_artikel(artikel1, 10)
firma.neuer_lager_artikel(artikel2, 10)
firma.neuer_lager_artikel(artikel3, 20)

# Bestellung erstellen
bestellung = Bestellung()
bestellung.neuer_artikel(artikel1)
bestellung.neuer_artikel(artikel2)
bestellung.neuer_artikel(artikel3)
firma.neue_bestellung(bestellung)

print(firma.einnahmen)