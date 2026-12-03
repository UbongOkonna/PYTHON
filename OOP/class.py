class Car:
    def __init__(self, brand, color, model, is_forsale=True):
        self.brand = brand
        self.color = color
        self.model = model
        self.is_forsale = is_forsale

    def sell(self):
        self.is_forsale = False
        return f"The {self.color} {self.brand} {self.model} model has been sold!"

car1 = Car("toyota", "Red", "2026")
car2 = Car("ford", "Black", "2026")


print(car1.is_forsale)
print(car1.sell())
print(car1.is_forsale)
print(car2.sell())

# inheritance

class Truck(Car):
    def load_cargo(self):
        return f"The {self.color} {self.brand} is loaded with heavy goods!"

truck1 = Truck("Hilux", "Black", "2025")

print(truck1.is_forsale)
print(truck1.load_cargo())
print(truck1.sell())


class ElectricCar(Car):
    def __init__(self, brand, color, battery_size, is_forsale=True):
        super().__init__(brand, color, is_forsale)
        self.battery_size = battery_size

    def battery_info(self):
        return f"this {self.brand} has a {self.battery_size} kwh battery,"

evl = ElectricCar("tesla", "silver", 75)

print(evl.battery_info())
print(evl.sell())
print(evl.is_forsale)
print(evl.brand)

print(isinstance(car1, Truck))
print(issubclass(Truck, Car))

