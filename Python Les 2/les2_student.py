class Student:
    def __init__(self, naam, leeftijd, opleiding):
        self.naam = naam
        self.leeftijd = leeftijd
        self.opleiding = opleiding

    def begroet(self):
        print(f"Hallo, ik ben {self.naam}, ik ben {self.leeftijd} jaar en ik volg de opleiding {self.opleiding}.")


student1 = Student("Ali", 19, "Software Developer")
student2 = Student("Sara", 20, "Cyber Security")
student3 = Student("Nimrod", 18, "Data Science")
student1.begroet()
student2.begroet()
student3.begroet()