# Base class for a smartphone
class Smartphone:
    def __init__(self, brand, model, storage_gb):
        self.brand = brand
        self.model = model
        self.storage_gb = storage_gb
    
    def phone_info(self):
        return f"{self.brand} {self.model} with {self.storage_gb}GB storage"

    def make_call(self, number):
        return f"Calling {number} from {self.brand} {self.model}"

# Inherited class adding extra features
class SmartWatch(Smartphone):
    def __init__(self, brand, model, storage_gb, sport_mode):
        super().__init__(brand, model, storage_gb)
        self.sport_mode = sport_mode
    
    def track_exercise(self):
        return f"Tracking exercise in {self.sport_mode} mode"

# Base class for Vehicles for polymorphism
class Vehicle:
    def move(self):
        pass

# Child classes overriding move() for polymorphism
class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"

# Function demonstrating polymorphism by calling move() on different Vehicle objects
def travel(vehicle):
    print(vehicle.move())

# Example usage
if __name__ == "__main__":
    # Smartphone and SmartWatch example
    phone = Smartphone("Apple", "iPhone 13", 256)
    watch = SmartWatch("Apple", "Watch Series 7", 16, "running")

    print(phone.phone_info())  # Outputs: Apple iPhone 13 with 256GB storage
    print(phone.make_call("123-456-7890"))  # Calling 123-456-7890 from Apple iPhone 13

    print(watch.phone_info())  # Inherited method: Apple Watch Series 7 with 16GB storage
    print(watch.track_exercise())  # Tracking exercise in running mode

    # Polymorphism with Vehicles
    car = Car()
    plane = Plane()
    boat = Boat()

    for v in (car, plane, boat):
        travel(v)
# Outputs:
# Driving 🚗
# Flying ✈️
# Sailing ⛵

