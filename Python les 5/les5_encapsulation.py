class Student:
    # Constructor
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self._leeftijd = leeftijd

    # Geeft de leeftijd terug
    def get_leeftijd(self):
        return self._leeftijd

    # Past de leeftijd aan met controle
    def set_leeftijd(self, nieuwe_leeftijd):
        if nieuwe_leeftijd < 0:
            print("Leeftijd mag niet negatief zijn!")
            return

        if nieuwe_leeftijd > 130:
            print("Leeftijd mag niet hoger zijn dan 130!")
            return

        self._leeftijd = nieuwe_leeftijd

    # Verhoogt de leeftijd met 1
    def verjaar(self):
        self.set_leeftijd(self.get_leeftijd() + 1)


# Student maken
s1 = Student("Ali", 19)

# Leeftijd tonen
print(s1.get_leeftijd())

# Leeftijd aanpassen
s1.set_leeftijd(20)
print(s1.get_leeftijd())

# Ongeldige leeftijd testen
s1.set_leeftijd(-5)

# Te hoge leeftijd testen
s1.set_leeftijd(150)

# Een jaar ouder worden
s1.verjaar()
print(s1.get_leeftijd())