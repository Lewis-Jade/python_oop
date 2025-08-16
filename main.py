class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self._price = price   # Encapsulation: made "private-like" with underscore

    def get_phone_info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Price: ${self._price}"

    def get_price(self):   # Encapsulation: controlled access to price
        return f"Price: ${self._price}"

    def make_call(self, number):
        return f"Calling {number} from {self.model}..."


# Child class 1: Android
class Android(Smartphone):
    def __init__(self, brand, model, price, android_version):
        super().__init__(brand, model, price)
        self.android_version = android_version

    # Polymorphism: override make_call()
    def make_call(self, number):
        return f"{self.model} (Android {self.android_version}) calling {number} with Google Dialer..."


# Child class 2: iPhone
class iPhone(Smartphone):
    def __init__(self, brand, model, price, ios_version):
        super().__init__(brand, model, price)
        self.ios_version = ios_version

    # Polymorphism: override make_call()
    def make_call(self, number):
        return f"{self.model} (iOS {self.ios_version}) calling {number} with FaceTime..."


# --------------------------
# Testing the classes
# --------------------------
smartphone_obj = Smartphone("Apple", "iPhone 14", 999)
android_obj = Android("Samsung", "S23", 1200, "14")
iphone_obj = iPhone("Apple", "iPhone 15", 1500, "17")

print(smartphone_obj.get_phone_info())
print(smartphone_obj.make_call("+254712345678"))
print(smartphone_obj.get_price())

print("\n" + "-"*40 + "\n")

print(android_obj.get_phone_info())
print(android_obj.make_call("+254700111222"))
print(android_obj.get_price())

print("\n" + "-"*40 + "\n")

print(iphone_obj.get_phone_info())
print(iphone_obj.make_call("+254733444555"))
print(iphone_obj.get_price())
