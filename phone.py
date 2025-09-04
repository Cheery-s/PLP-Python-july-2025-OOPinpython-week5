
# Assignment 1: Smartphone 

# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child Class (Inheritance + Encapsulation)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # inherit brand and model
        self.storage = storage
        self.battery = battery

    def call(self, contact):
        return f"📞 Calling {contact}..."

    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        return f"🔋 Battery charged to {self.battery}%"

    def phone_info(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}%"


# Create Smartphone objects
phone1 = Smartphone("Apple", "iPhone 14", 128, 75)
phone2 = Smartphone("Samsung", "Galaxy S22", 256, 70)
phone3 = Smartphone("Redmi", "Note10 pro", 128,25 )
phone4 = Smartphone("Infinix", "Hot 50", 256, 60)

print("=== Smartphone Demo ===")
print(phone1.phone_info())
print(phone1.call("Mom"))
print(phone1.charge(20))

print("\n" + phone2.phone_info())
print(phone2.call("Dad"))
print(phone2.charge(50))

print("\n" + phone3.phone_info())
print(phone3.call("Taiwo"))
print(phone3.charge(40))

print("\n" + phone4.phone_info())
print(phone4.call("Uncle"))
print(phone4.charge(60))


# Activity 2: Polymorphism Challenge


class Vehicle:
    def move(self):
        pass   # placeholder for polymorphism


class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road!"


class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky!"


class Boat(Vehicle):
    def move(self):
        return "⛵ Sailing on water!"
class Truck(Vehicle):
    def move(self):
        return "The truck is full of load!"



print("\n=== Polymorphism Demo ===")
vehicles = [Car(), Plane(), Boat(),Truck()]

for v in vehicles:
    print(v.move())
