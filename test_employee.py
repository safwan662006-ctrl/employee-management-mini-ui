from employee import Employee

employee1 =Employee(101, "john", "john@example.com")
employee2 =Employee(102, "peter", "peter@example.com")

print(employee1.display_details())
print(employee2.display_details())

from developer import Developer

developer = Developer(201, "peter", "peter@example.com", "Python")
print(developer.display_details())

from manager import Manager

manager = Manager(301, "David", "david@example.com", 10)
print(manager.display_details())

