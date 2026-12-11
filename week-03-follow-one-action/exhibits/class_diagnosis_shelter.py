class Pet:
    def __init__(self, name):
        self.name = name
        self.owner = None

class Shelter:
    def __init__(self):
        self.pets = []

    def adopt(self, name, adopter):
        for pet in self.pets:
            if pet.name == name and pet.owner is None:
                pet.owner = adopter
                return pet
        raise ValueError("Not available")

shelter = Shelter()
shelter.pets.append(Pet("Mochi"))
shelter.adopt("Mochi", "Ana")

# Follow One Action, out loud: Trigger, Object, Method, Check, State change.
# Trigger:
# Object:
# Method:
# Check:
# State change:
