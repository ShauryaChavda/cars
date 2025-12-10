class BMW:
    def maxspeed(self):
        print("The BMW's max speed is 247 km/h")
    def fueltype(self):
        print("The BMW's fuel type is petrol")
class Ferrari:
    def maxspeed(self):
        print("The Ferrari's max speed is 247 km/h")
    def fueltype(self):
        print("The Ferrari's fuel type is electric")
bmw=BMW()
fe=Ferrari()
for a in (bmw,fe):
    a.maxspeed()
    a.fueltype()