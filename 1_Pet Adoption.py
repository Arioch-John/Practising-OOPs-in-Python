class Pet:
    def __init__ (self, name, species, age):
        self.name = name
        self.species = species
        self.age = age
        self.is_adopted = False

    def display_info(self):
        print(f"{self.name} is a {self.species}, {self.age} years old")
    
    def adopt(self):
        self.is_adopted = True
        print(f"{self.name} the {self.species} is adopted.")


class Adopter:
    def __init__ (self, name):
        self.name = name
        self.adopted_pets = []
    
    def adopt_pet(self, pet):
        if not pet.is_adopted:
            pet.adopt()
            self.adopted_pets.append(pet)
        else:
            print(f"{pet.name} is already adopted.")

    def show_adopted_pets(self):
        print(f"{self.name} has adopted the following pets:" )
        for pet in self.adopted_pets:
            print(f"{pet.name} ({pet.species})")

pet1= Pet("Buddy","Dog", 3)
pet2= Pet("Mittens","Cat",2)

person1= Adopter("Alice")

person1.adopt_pet(pet1)
person1.adopt_pet(pet2)

person1.show_adopted_pets()