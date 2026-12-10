# class Car:
#     def move(self):
#         return "Driving on the read"

# class Boat:
#     def move(self):
#         return "Sailing on the water"

# class Plane:
#     def move(self):
#         return "Flying in the sky"

# # create one object from each class
# car1 = Car()
# boat1 = Boat()
# plane1 = Plane()

# # put them all in a single list
# vehicles = [car1, boat1, plane1]

# # loop through and call the EXACT SAME method name on all of them
# for vehicles in vehicles:
#     print(vehicles.move())

class Car:
    def __init__(self,brand):
        self.brand = brand

    def fuel_type(self):
        return f"{self.brand} uses petrol"

class ElectricCar(Car):
    def fuel_type(self):
        return f"{self.brand} uses electricity"

car1 = Car("toyota")
ev1 = ElectricCar("tesla")

print(car1.fuel_type())
print(ev1.fuel_type())
