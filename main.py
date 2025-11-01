class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print("тварина видає звук")

    def info(self):
        print(f"Ім'я: {self.name}, Вік: {self.age}")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} гав гав")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} мяу мяу")

dog = Dog("Ральф", 5)
cat = Cat("cshrj", 3)

dog.info()
dog.speak()

cat.info()
cat.speak()