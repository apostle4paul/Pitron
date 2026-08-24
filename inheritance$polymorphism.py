# class Vehicles:     
#     def __init__(self, brand):         
#         self.brand = brand     
        
#     def drive(self):
#         print(f"The {self.brand} is driving")


# class Car(Vehicles):         
#     def __init__(self, brand, model):
        
#         super().__init__(brand) 
#         self.model = model
        
# car1=Car("Toyota", 2020)
# print(car1.drive())



# class Person:
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age
# class Student(Person):
#     def __init__(self, name, age, student_id):
#         super(). __init__(name, age)
#         self.student_id= student_id
#     def __str__(self):
#         return f"a student witht the name {self.name} with age {self.age} and id {self.student_id}"
# student1=Student("almaz", 21,1234)
# print(student1)


# 


class Account:
    def statement(self):
        print(f"this is the account")
class SavingAccount:
    def statement(self):
        print(f"this is the saving account")
class CurrentAccount:
    def statement(self):
        print(f"this is the current account")

accounts=[
    Account(),
    SavingAccount(),
    CurrentAccount()
]

for i in accounts:
    i.statement()

    