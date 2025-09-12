class Car:
    def __init__(self, make, model_name, top_speed, color):
        self.make = make
        self.model_name = model_name
        self.top_speed = top_speed
        self.color = color

    # Variables
        self._current_speed = 0
    @property
    def current_speed(self):
        return self._current_speed

    @current_speed.setter
    def current_speed(self, value):
        if value <= self.top_speed:
            self._current_speed = value
        else:
            raise ValueError(f"Value {value} exceeds top speed of {self.top_speed}")
        
#car = Car(make="Ford", model_name="Mustang", top_speed=250, color="red")
#print(car.current_speed)

#car = Car(make="Ford", model_name="Mustang", top_speed=250, color="Red")
#car.current_speed = 40
#print(car.current_speed)

class Truck(Car):
    def __init__(self, max_load, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.max_load = max_load

truck = Truck(make="Mecedes", model_name="Actros", color="Black", top_speed=90, max_load=1200)
print(truck.max_load)

class Truck(Car):
   def __init__(self, make, model_name, top_speed, color, max_load):
       self.make = make
       self.model_name = model_name
       self.top_speed = top_speed
       self.color = color

       # Variables
       self._current_speed = 0
       self.max_load = max_load

class Truck(Car):
   def __init__(self, max_load, *args, **kwargs):
       super().__init__(*args, **kwargs)
       self.max_load = max_load


truck = Truck(make="Mercedes", model_name="Sprinter", color="Black", top_speed=90, max_load=1200)
car = Car(make="Ford", model_name="Mustang", top_speed=250, color="red")
print(isinstance(car, Truck))
print(isinstance(car, Car))
print(isinstance(truck, Car))
