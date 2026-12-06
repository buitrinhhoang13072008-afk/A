import random


class car:
    def __init__(self, reg, maxs):
        self.reg = reg
        self.maxs = maxs
        self.speed = 0
        self.distance = 0

    def accelerate(self, acceleration):
        if self.speed + acceleration > self.maxs:
            self.speed = self.maxs
        elif self.speed + acceleration < 0:
            self.speed = 0
        else:
            self.speed += acceleration

    def drive(self, hours):
        self.distance += hours * self.speed

    def show(self):
        print(f"the car's registration number is {self.reg}")
        print(f"the car's max speed is {self.maxs}")
        print(f"the car's distance is {self.distance}")
        print("\n")

class electricCar(car):
    def __init__(self, reg, maxs, cap):
        super().__init__(reg, maxs)
        self.cap = cap

class gasCar(car):
    def __init__(self, reg, maxs, volum):
        super().__init__(reg, maxs)
        self.volum = volum

if __name__ == "__main__":
    e_car = electricCar("ABC-15", 180, 52.5)
    g_car = gasCar("ACD-123", 165, 32.3)

    e_car.accelerate(120)
    g_car.accelerate(110)

    e_car.drive(3)
    g_car.drive(3)

    print(f"Electric car ({e_car.reg}) distance: {e_car.distance} km")
    print(f"Gas car ({g_car.reg}) distance: {g_car.distance} km")