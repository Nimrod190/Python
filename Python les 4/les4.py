class Student:
    # Constructor van de class
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    # Laat de student zichzelf voorstellen
    def begroet(self):
        print(f"Hallo, ik ben {self.naam}!")


# Lijst met studenten
studenten = [
    Student("Ali", 19),
    Student("Sara", 20),
    Student("Jan", 18)
]

# Begroet alle studenten
for s in studenten:
    s.begroet()

# Tel hoeveel studenten 18 jaar of ouder zijn
aantal_18_plus = 0

for s in studenten:
    if s.leeftijd >= 18:
        aantal_18_plus += 1

print("Aantal studenten van 18 jaar of ouder:", aantal_18_plus)

# Bereken de gemiddelde leeftijd
totaal_leeftijd = 0

for s in studenten:
    totaal_leeftijd += s.leeftijd

gemiddelde = totaal_leeftijd / len(studenten)

print("Gemiddelde leeftijd:", gemiddelde)