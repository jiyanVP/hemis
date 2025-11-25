class Person:
    def __init__(self,name,phone,age):
        self.name = name
        self.phone = phone
        self.age = age

    def show(self):
        print(f'name: {self.name} phone: {self.phone} age: {self.age}')

class Student(Person):
    def __init__(self,name,phone,age,studentid,groupid):
        super().__init__(name,phone,age)
        self.studentid = studentid
        self.groupid = groupid

    def show(self):
        print(f'name: {self.name} sid: {self.studentid} gid: {self.groupid}')

p1 = Person('asilbek', '123456', 23)
s1 = Student('asil', '2345',44,67890,78)

p1.show()
s1.show()