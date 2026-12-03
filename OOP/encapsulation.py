class Car:
    def __init__(self, brand, color, price):
        self.brand = brand
        self.color = color
        self.__price = price

    def get_price(self):
        return f"${self.__price:,}"

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
            print("price updated successfully!")
        else:
            print("error: price cannot be zero or negative!")

car1 = Car("toyota", "Red", 8500000)

print(car1.get_price())

car1.set_price(-2000)
print(car1.get_price())

car1.set_price(9200000)
print(car1.get_price())