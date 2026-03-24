class Person:
    def __init__(self, name):
        self.__name = name  

    def show_name(self):
        print(self.__name)

p = Person("Ali")
p.show_name()
# _______________________________
class Student:
    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

s = Student(85)
print(s.get_marks())
# _______________________
class Car:
    def __init__(self, speed):
        self.__speed = speed

    def set_speed(self, speed):
        self.__speed = speed

    def get_speed(self):
        return self.__speed

c = Car(100)
c.set_speed(150)
print(c.get_speed())
# ______________________________
class Car:
    def __init__(self, speed):
        self.__speed = speed

    def set_speed(self, speed):
        self.__speed = speed

    def get_speed(self):
        return self.__speed

c = Car(100)
c.set_speed(150)
print(c.get_speed())