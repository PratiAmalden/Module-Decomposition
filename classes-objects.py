class Person:
    def __init__(self, name: str, age: int, preferred_operating_system: str):
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system


# Creating instances of Person
imran = Person("Imran", 22, "Ubuntu")
print(imran.name)
print(imran.address) # mypy: error: "Person" has no attribute "address"

eliza = Person("Eliza", 34, "Arch Linux")
print(eliza.name)
print(eliza.address) # mypy: error: "Person" has no attribute "address"

# We can use the class name (Person) in type annotations
def is_adult(person: Person) -> bool: 
    return person.age >= 18

print(is_adult(imran))

# A function to trigger mypy error
def get_pet_name(person: Person) -> str:
    return person.pet_name # mypy error: "Person" has no attribute "pet_name"