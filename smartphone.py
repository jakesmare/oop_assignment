class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"

class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model) 
        self.os = os
        self.storage = storage

    __security_pin = "1234"

    def call(self, contact):
        print(f"📞 Calling {contact} from {self.brand} {self.model}...")

    def unlock(self, pin):
        if pin == self.__security_pin:
            print("🔓 Phone Unlocked!")
        else:
            print("❌ Wrong PIN!")

    def details(self):
        return f"{self.info()} runs {self.os} with {self.storage}GB storage"

phone1 = Smartphone("Apple", "iPhone 15", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S24", "Android", 512)

print(phone1.details())
phone1.call("Alice")
phone1.unlock("1234")   # Correct PIN
phone2.unlock("0000")   # Wrong PIN
