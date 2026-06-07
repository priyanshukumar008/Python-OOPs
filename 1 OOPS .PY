# 1) Basic class and object


# ==============================================================================
# 📚 OOPs Core Concepts: Class and Object
# ==============================================================================

# 1) CLASS:
# A Class is a "blueprint" or a logical template used to create objects. 
# It does not allocate memory when defined; it merely specifies what attributes (data) 
# and methods (behavior) the objects created from it will have.
# Example: The design or blueprint of a "Car".

# 2) OBJECT:
# An Object is a "real-world entity" and an instance of a class. 
# When an object is created, memory is allocated to it in the system. 
# You can create multiple unique objects from a single class.
# Example: Actual cars like "Tata XUV300" or "Maruti Swift" built using that blueprint.
# ==============================================================================


# create a car class with attributes likes brand and model. Then create 
# an instance of this class 

# class Car:
#     def __init__(self, brand,model):
#         self.brand = brand
#         self.model = model

# my_car = Car("Tata", "XUV300")
# print(my_car.brand)  # Output: Tata
# print(my_car.model)  # Output: XUV300

# my_car2 = Car("Maruti", "Swift")
# print(my_car2.brand)  # Output: Maruti
# print(my_car2.model)  # Output: Swift



# 2) class methods and self
# 
# Add a method to the car class that displays the full name of the car
# brand and model.


# class Car:
#     def __init__(self, brand,model):
#         self.brand = brand
#         self.model = model

#     def full_name(self):
#         return f"{self.brand} {self.model}"



# my_car = Car("Tata", "XUV300")
# print(my_car.brand)  # Output: Tata
# print(my_car.model)  # Output: XUV300
# print(my_car.full_name())  # Output: Tata XUV300



# my_car2 = Car("Maruti", "Swift")
# print(my_car2.brand)  # Output: Maruti
# print(my_car2.model)  # Output: Swift



# 3) Inheritance

# create a electric car class that inherits form the car class and his an
# addional attribute called battery_size.


class Car:
    def __init__(self, brand,model):
        self.brand = brand
        self.model = model

    def full_name(self):
        return f"{self.brand} {self.model}"


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  # Call the parent class constructor
        self.battery_size = battery_size   


my_electric_car = ElectricCar("Tesla", "Model 3", "75 kWh")
print(my_electric_car.brand)  # Output: Tesla
print(my_electric_car.model)  # Output: Model 3
print(my_electric_car.battery_size)  # Output: 75 kWh
print(my_electric_car.full_name())  # Output: Tesla Model 3



my_car = Car("Tata", "XUV300")
print(my_car.brand)  # Output: Tata
print(my_car.model)  # Output: XUV300
print(my_car.full_name())  # Output: Tata XUV300



my_car2 = Car("Maruti", "Swift")
print(my_car2.brand)  # Output: Maruti
print(my_car2.model)  # Output: Swift


# 4) Encapsulation

# modify the car class to encapulate the brand attribute, making it private 
#  and provide a getter method to access it.


class BankAccount:
    def __init__(self, account_number, balance):
        self.__account_number = account_number  # Private attribute
        self.__balance = balance

    def get_account_number(self):
        return self.__account_number
    def get_balance(self):
        return self.__balance
    
account = BankAccount("123456789", 1000)
print(account.get_account_number())  # Output: 123456789
print(account.get_balance())  # Output: 1000



class Car:
    def __init__(self, brand, model):
        self.__brand=brand # Private attribute
        self.model=model

    def get_brand(self):
        return self.__brand
    
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  # Call the parent class constructor
        self.battery_size = battery_size

my_electric_car = ElectricCar("Tesla", "Model 3", "75 kWh")
print(my_electric_car.get_brand())  # Output: Tesla 


# privet ko show karne ke liye getter ka use karte hai hai def get_brand(self): return self.__brand


# polymorphism

class Bike:
    def __init__(self, brand, model):
        self.brand =brand
        self.model=model
    
    def fuel_type(self):
        return "Petrol" 

class electricBike(Bike):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  # Call the parent class constructor
        self.battery_size = battery_size    
    
    def fuel_type(self):
        return "Electric"
    
my_bike = Bike("Honda", "CBR500R")
print(my_bike.fuel_type())  # Output: Petrol

my_electric_bike = electricBike("Zero", "SR/F", "14.4 kWh")
print(my_electric_bike.fuel_type())  # Output: Electric










