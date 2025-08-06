class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing 🚤")

class Bicycle:
    def move(self):
        print("Pedaling 🚴")

# Create a list of different vehicles
vehicles = [Car(), Plane(), Boat(), Bicycle()]

# Loop through and call the move() method
for vehicle in vehicles:
    vehicle.move()