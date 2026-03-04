# Animal classes demonstrating inheritance and method overriding

class Animal :
    def __init__(self, name, color, age) :
        self.name = name
        self.color = color
        self.age = age

    def eat(self) :
        print(f"I, {self.name}, am eating lunch")

    def bark(self):
        print("My name is " + self.name)

class Dog(Animal) :
    def bark(self):
        print("My name is " + self.name +", 汪汪！")

class Cat(Animal) :
    def bark(self):
        print("My name is " + self.name +", 喵喵！")


if __name__ == '__main__' :
    dog1 = Dog("mingming", color="black", age=26)
    cat1 = Cat("qiaoqiao", color="white", age=18)

    dog1.eat()
    cat1.eat()

    dog1.bark()
    cat1.bark()
