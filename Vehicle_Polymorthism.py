class BMW:

    def fuel_type(self):
        print("BMW uses Premium Unleaded Fuel but can tolerate Regular Unleaded Fuel.")

    def max_speed(self):
        print("BMW has a maximum speed of 155 mph.")

class Ferrari:

    def fuel_type(self):
        print("Ferrari strictly uses Premium Unleaded Fuel.")

    def max_speed(self):
        print("Ferrari has a maximum speed of 211 mph.")

for car in (BMW(), Ferrari()):
    car.fuel_type()
    car.max_speed()