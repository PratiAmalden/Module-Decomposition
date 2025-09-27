from dataclasses import dataclass
from datetime import date

# A Person class using @datatype which uses a datetime.date for date of birth instead of int for age
@dataclass(frozen=True)
class Person:
    name: str
    date_of_birth: date
    preferred_operating_system: str

    def is_adult(self) -> bool:
        today = date.today()
        age = today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )
        return age >= 18

imran1 = Person("Imran", date(2001, 5, 14), "Ubuntu")  # We can call this constructor - @dataclass generated it for us.
print(imran1)  # Prints Person1(name='Imran', date_of_birth=datetime.date(2001, 5, 14), preferred_operating_system='Ubuntu')

imran3 = Person("Imran", date(2001, 5, 14), "Ubuntu")
print(imran1 == imran3)  # Prints True