# Parent class
class Vehicle:
    def move(self):
        pass  # placeholder, will be overridden by child classes


# Child classes
class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road"


class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky"


class Boat(Vehicle):
    def move(self):
        return "🚤 Sailing on the water"


class Bicycle(Vehicle):
    def move(self):
        return "🚴 Riding on the track"


# -----------------------
# Polymorphism in action
# -----------------------
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    print(v.move())
