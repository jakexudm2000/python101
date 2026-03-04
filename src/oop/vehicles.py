# Vehicle class example

class Car:
    def __init__(self, make, model, colour, year):
        self.make = make
        self.model = model
        self.colour = colour
        self.year = year
        return

    def introduce(self):
        print(self.make, self.model, self.colour, self.year)

if __name__ == "__main__":
    car1 = Car("Ford", "Mustang", "Red", "2017")
    car2 = Car("Benz", "MLS350", "White", "2020")

    car1.introduce()
