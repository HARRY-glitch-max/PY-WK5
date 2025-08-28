#creating Smartphone OOP with Polymorphism & Encapsulation
#QUESTION 1
# Base class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.__battery = battery   

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.model} charged to {self.__battery}%")

    def use(self, hours):
        self.__battery = max(0, self.__battery - hours*10)
        print(f"{self.model} battery now at {self.__battery}%")

    def get_battery(self):
        return self.__battery

    def specs(self):
        return f"{self.brand} {self.model} with {self.__battery}% battery"

# Child class (Inheritance + Polymorphism)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery, gpu):
        super().__init__(brand, model, battery)  # inherit from Smartphone
        self.gpu = gpu

    
    def use(self, hours):
        self._Smartphone__battery = max(0, self._Smartphone__battery - hours*20)
        print(f"{self.model} (Gaming Mode) battery now at {self.get_battery()}%")

    def specs(self):
        return f"{self.brand} {self.model} (Gaming) with GPU {self.gpu} and {self.get_battery()}% battery"

# Child class (different behavior)
class CameraPhone(Smartphone):
    def __init__(self, brand, model, battery, megapixels):
        super().__init__(brand, model, battery)
        self.megapixels = megapixels

    
    def use(self, hours):
        self._Smartphone__battery = max(0, self._Smartphone__battery - hours*5)
        print(f"{self.model} (Camera Mode) battery now at {self.get_battery()}%")

    def specs(self):
        return f"{self.brand} {self.model} (Camera) with {self.megapixels}MP and {self.get_battery()}% battery"



phones = [
    Smartphone("Nokia", "Classic", 80),
    GamingPhone("Asus", "ROG", 100, "AdrenoX"),
    CameraPhone("Samsung", "Galaxy S25", 90, 200)
]

for phone in phones:
    print(phone.specs())
    phone.use(2)  
    print(phone.specs())






    #QUESTION 2
    #creating Vehicles & Animals with Polymorphism
    # Base class (optional)
class Mover:
    def move(self):
        raise NotImplementedError("Subclass must implement this method")


class Car(Mover):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Mover):
    def move(self):
        print("✈️ Flying in the sky...")

class Boat(Mover):
    def move(self):
        print("⛵ Sailing on the water...")


class Dog(Mover):
    def move(self):
        print("🐕 Running on four legs...")

class Bird(Mover):
    def move(self):
        print("🐦 Flying with wings...")

class Fish(Mover):
    def move(self):
        print("🐟 Swimming in the water...")

# ---------- Testing Polymorphism 🎭 ----------
movers = [Car(), Plane(), Boat(), Dog(), Bird(), Fish()]

for m in movers:
    m.move()   
