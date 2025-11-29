class Student:
    def __init__(self, name , age):    
        self.name = name 
        self.age = age


student1 = Student("Messi", 30)
student2 = Student("Ronaldo", 35)

print("The name of student1 is: ", student1.name)
print("The age of student1 is: ", student1.age)
print("The name of student2 is: ", student2.name)
print("The age of student2 is: ", student2.age) 