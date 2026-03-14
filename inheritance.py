# Python 继承

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

# 多继承
class Bird(Animal):
    def fly(self):
        return "Flying"

class Parrot(Dog, Bird):
    def dance(self):
        return "Dancing"

# 多态
def make_speak(animal):
    print(f"{animal.name} says: {animal.speak()}")

dog = Dog("Buddy")
cat = Cat("Whiskers")

make_speak(dog)
make_speak(cat)

# isinstance
print(f"dog is Animal: {isinstance(dog, Animal)}")
print(f"dog is Dog: {isinstance(dog, Dog)}")
