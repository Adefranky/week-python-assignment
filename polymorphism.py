# polymorphism.py

class Vehicle:
    def move(self):
        pass


class Car(Vehicle):
    def move(self):
        return "Driving on the road "


class Plane(Vehicle):
    def move(self):
        return "Flying in the sky "


class Boat(Vehicle):
    def move(self):
        return "Sailing on the water "


# Testing polymorphism
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        print(v.move())
