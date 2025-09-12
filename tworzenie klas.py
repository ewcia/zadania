class Car:
    def __init__(self, make, model_name, top_speed, color):
        self.make = make
        self.model_name = model_name
        self.top_speed = top_speed
        self.color = color
        
        # Variables
        self.current_speed = 0

    def __str__(self):
        return f'{self.color} {self.make} {self.model_name}'
    def __repe__(self):
        return f"Car(make={self.make} model={self.model_name}, top_speed={self.top_speed}, color={self.color})"
    def __eq__(self, other):
        return (
        self.make == other.make and
        self.model_name == other.model_name and
        self.top_speed == other.top_speed and
        self.color == other.color
        )
    def __gt__(self, other):
        return self.top_speed > other.top_speed
    def get_make(car):
        return car.make
    def accelerate(self, step=10):
       self.current_speed += step

    def decelerate(self, step=10):
       self.current_speed -= step
    
    def set_current_speed(self, value):
        if value <= self.top_speed:
            self.current_speed = value
        else:
            raise ValueError(f"Value {value} exceeds top speed of {self.top_speed}")

mustang = Car(make="Ford", model_name="Mustang", color="Yellow", top_speed=250)
#print(mustang)
#print(mustang.make)


print(mustang)
car = Car(make="Ford", model_name="Mustang", top_speed=250, color="Red")
print(car)

car_one = Car(make="Ford", model_name="Mustang", top_speed=260, color="Red")
car_two = Car(make="Ford", model_name="Mustang", top_speed=250, color="Red")
print(car_one > car_two)

car_one = Car(make="Ford", model_name="Mustang", top_speed=250, color="Red")
car_two = Car(make="Ford", model_name="Fiesta", top_speed=200, color="Blue")
car_three = Car(make="Porsche", model_name="911", top_speed=320, color="Black")
cars = [car_one, car_two, car_three]
by_speed = sorted(cars, key=lambda car: car.top_speed)
by_make = sorted(cars, key=lambda car: car.make)
lambda car: car.make

car = Car(make="Ford", model_name="Mustang", top_speed=250, color="Red")
print(car.current_speed)

car.accelerate()
print(car.current_speed)

car.accelerate(640)
print(car.current_speed)
car = Car(make="Ford", model_name="Mustang", top_speed=250, color="Red")
print(car.current_speed = 100)