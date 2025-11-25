import re

class Student:
    def __init__(self,name,age,phone,email):
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email

class Group:
    def __init__(self,tittle,profession):
        self.tittle = tittle
        self.profession = profession
        self.students = []

    def add_student(self):
        nomer = r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
        emm = r'[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+'

        name = input("Name:")
        age = int(input("Age:"))
        while True:
            phone = input("Tel raqam: ")

            if not re.match(nomer, phone):
                print("Raqam xato kiritilgan!")
                kod = input("1. Qayta urinish\n2. Chiqish\n>>> ")

                if kod == '1':
                    continue
                elif kod == '2':
                    return
                else:
                    print("Noto‘g‘ri buyruq!")
                    continue
            break

        while True:
            email = input("Email: ")

            if not re.match(emm,email):
                print("Email xato!")
                kod = input('1.Qayta urinish \n 2.Chiqish \n>>> ')

                if kod == '1':
                    continue
                elif kod == '2':
                    return
                else:
                    print("Notogri buyruq!")
                    continue
            break
        student = Student(name,age,phone,email)
        self.students.append(student)

    def view_student(self):
        count = 0
        for item in self.students:
            count += 1
            print(f'{count}. Name: {item.name} Age: {item.age} Phone: {item.phone} Email: {item.email}')

class OTM:
    def __init__(self,tittle):
        self.tittle = tittle
        self.groups = []

    def add_group(self):
        tittle = input("Tittle:")
        profession = input("Profession:")
        group = Group(tittle,profession)
        self.groups.append(group)

    def view_group(self):
        count = 0
        for item in self.groups:
            count += 1
            print(f'{count}. Tittle: {item.tittle} Proffesion: {item.profession}')

    def about(self):
        nomer = input("student tel raqami :")

        for itemcha in self.groups:
            for item in itemcha.students:
                if item.phone == nomer:
                    print(f'Name: {item.name} age: {item.age} phone: {item.phone} group: {itemcha.tittle} OTM: {self.tittle}')


class ERP:
    def __init__(self):
        self.tittle = 'ERP'
        self.otms = []

    def add_otms(self):
        tittle = input("Tittle:")
        otm = OTM(tittle)
        self.otms.append(otm)

    def view_otms(self):
        count = 0
        for item in self.otms:
            count += 1
            print(f'{count}. Tittle: {item.tittle}')

erp = ERP()


def group_manager(grr:Group):
    while True:
        kod = input('1.Add student \n 2.view student \n 3.break')
        if kod == '1':
            print("*******")
            grr.add_student()
            print("-------")
        elif kod == '2':
            print('******')
            grr.view_student()
            print("--------")
        elif kod == '3':
            break

def otm_manager(ott:OTM):
    while True:
        kod = input("1.Add group \n 2.View group \n 3.Group details \n 4.About the student \n 5.break : ")
        if kod == '1':
            print("**********")
            ott.add_group()
            print("----------")
        elif kod == '2':
            print("***********")
            ott.view_group()
            print("---------")
        elif kod == '3':
            print("*********")
            ott.view_group()
            print("---------")
            index = int(input("group_id :"))
            group = ott.groups[index - 1]
            group_manager(group)
        elif kod == '4':
            print("*********")
            ott.about()
            print("-----------")
        else:
            break

def erp_manager(err:ERP):
    while True:
        kod = input("1.Add otm \n 2.View otm \n 3.Otm details \n 4.break :")
        if kod == '1':
            print("**********")
            err.add_otms()
            print("------------")
        elif kod == '2':
            print("***********")
            err.view_otms()
            print("------------")
        elif kod == '3':
            print("***********")
            err.view_otms()
            print("------------")
            index = int(input("otm_id :"))
            otm = err.otms[index - 1]
            otm_manager(otm)
        else:
            break

erp_manager(erp)


