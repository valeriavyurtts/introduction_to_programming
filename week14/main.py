class Animal:
    def __init__(self, pet_name):
        self.name = pet_name
        self.ears = 2
        self.legs = 4
        self.tail = 1

class Cat(Animal):
    def _init_(self, pet_name):
        super()._init_(pet_name)

    def meow(self):
        print(f"{self.name}: Moew!")

    def hiss(self):
        print(f"{self.name}: Hsssss!")

    def cat_sees(self, other):
        if isinstance(other, Dog):
            self.meow()



class Dog(Animal):
    def _init_(self, pet_name):
        super()._init_(pet_name)

    def bark(self):
        print(f"{self.name}: Woof-Woof!")

    def dog_sees(self, other):
        if isinstance(other, Cat):
            self.bark()

my_cat = Cat("Snowball")
my_dog = Dog("Rex")


my_cat.meow()
my_dog.dog_sees(my_cat)
my_cat.cat_sees(my_dog)