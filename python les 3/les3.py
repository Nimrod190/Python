class Student:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def is_volwassen(self):
        return self.leeftijd >= 18


s1 = Student("Ali", 19)
s2 = Student("Sara", 20)
s3 = Student("Jan", 17)

studenten = [s1, s2, s3]

aantal_volwassen = 0

for student in studenten:
    print(student.naam, student.leeftijd, "- Volwassen:", student.is_volwassen())

    if student.is_volwassen():
        aantal_volwassen += 1

print("Aantal volwassen studenten:", aantal_volwassen)