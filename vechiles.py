class vehicle:
    def __init__(vehicleTYPE):
        print('vehicle is a' , vehicleTYPE)
class car(vehicle):
    def __init__(self):
        vehicle.__init__('car')

print(issubclass(car, vehicle))