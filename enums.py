from dataclasses import dataclass
from enum import Enum # it gives a closed set of valid values represented as a real type
from typing import List
import sys

class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"

@dataclass(frozen=True)
class Person:
    name: str
    age: int
    preferred_operating_system: OperatingSystem

@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: OperatingSystem

laptops = [
    Laptop(id=1, manufacturer="Dell", model="XPS", screen_size_in_inches=13, operating_system=OperatingSystem.ARCH),
    Laptop(id=2, manufacturer="Dell", model="XPS", screen_size_in_inches=15, operating_system=OperatingSystem.UBUNTU),
    Laptop(id=3, manufacturer="Dell", model="XPS", screen_size_in_inches=15, operating_system=OperatingSystem.UBUNTU),
    Laptop(id=4, manufacturer="Apple", model="macBook", screen_size_in_inches=13, operating_system=OperatingSystem.MACOS),
]

name = input("Enter your name: ")

age_str = input("Enter your age: ")
try:
    age = int(age_str)
except ValueError:
    print("Error: Age must be integer!", file=sys.stderr)
    sys.exit(1)

os_str = input("Enter your preferred operating system: ")
try:
    preferred_os = OperatingSystem(os_str)
except ValueError:
    print(f"Error: {os_str} is not valid operating system."
          f"Valid options: {[os.value for os in OperatingSystem]}", file=sys.stderr)
    sys.exit(1)

person = Person(name, age, preferred_os)
people: List[Person] = [person]

for person in people:
    matching_laptop = [l for l in laptops if l.operating_system == person.preferred_operating_system]
    print(f"There are {len(matching_laptop)} laptops available with {person.preferred_operating_system.value}")

    # Alternative options
    counts = {os: sum(1 for l in laptops if l.operating_system == os) for os in OperatingSystem}
    best_os, highest_count = max(counts.items(), key=lambda kv: kv[1])

    if len(matching_laptop) < highest_count:
        print(f"If {person.name} willing to accept {best_os.value}, "
              f"they're more likely to get it with {highest_count} availability")