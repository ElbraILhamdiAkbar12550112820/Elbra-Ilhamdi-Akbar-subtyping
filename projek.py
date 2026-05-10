#1
class Animal:
  def speak(self):
    print("Animal sound")

class Dog(Animal):
  def speaks(self):
    print("Wooof... woof...")

def make_sound(animal: Animal):
    print("Sedang menjalankan method speak")
    animal.speak()

dog = Dog()
make_sound(dog)

#2
def process(items: list[int]):
    ...

#3
class Vehicle:
    pass

class Car(Vehicle):
    pass

#4
from typing import Protocol

class Flyable(Protocol):
    def fly(self) -> None:
        ...

class Bird:
    def fly(self):
        print("flying")

#5
from typing import Sequence

dogs: Sequence[Dog]
animals: Sequence[Animal] = dogs

#6
class FakeDuck:
    def quack(self):
        print("quack")

class Contoh:
    def tambah(self, a, b):
        print(a + b)

class ContohB:
    def tambah(self, nama, prodi):
        print("Hai " + nama)
        print("Prodi " + prodi)

def hitung_tambah(obj: Contoh, a, b):
    obj.tambah(a, b)

contoh = FakeDuck()
hitung_tambah(contoh, 10, 27)

#7
from typing import Protocol

class Writer(Protocol):
    def write(self, text: str) -> None:
        ...

class FileWriter:
    def write(self, text: str) -> None:
        print(text)

def save(writer: Writer):
    writer.write("hello")