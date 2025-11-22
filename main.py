class Student:
    def __init__(self, name, phone, age, email):
        self.name = name
        self.phone = phone
        self.age = age
        self.email = email


class Group:
    def __init__(self, title, profession):
        self.title = title
        self.profession = profession
        self.students = []

    def add_student(self):
        name = input("Talaba ismi: ")
        phone = input("Telefon raqami: ")
        age = input("Yoshi: ")
        email = input("Email: ")
        student = Student(name, phone, age, email)
        self.students.append(student)

    def view_students(self):
        count = 0
        for item in self.students:
            count = count + 1
            print(f'{count}. name:{item.name} phone:{item.phone} age:{item.age} email:{item.email}')

    def delete_student(self):
        self.view_students()
        index = int(input("O‘chiriladigan talaba raqami: "))
        self.students.pop(index - 1)
        print("Talaba o‘chirildi.")

    def edit_student(self):
        self.view_students()
        index = int(input("Tahrirlanadigan talaba raqami: "))
        s = self.students[index - 1]

        s.name = input("Yangi ism: ")
        s.phone = input("Yangi telefon: ")
        s.age = input("Yangi yosh: ")
        s.email = input("Yangi email: ")
        print("Talaba tahrirlandi.")


class OTM:
    def __init__(self, title):
        self.title = title
        self.groups = []

    def add_group(self):
        title = input("Guruh nomi: ")
        profession = input("Yo‘nalish: ")
        group = Group(title, profession)
        self.groups.append(group)

    def view_groups(self):
        count = 0
        for item in self.groups:
            count = count + 1
            print(f'{count}. title:{item.title} profession:{item.profession}')

    def edit_otm(self):
        self.title = input("OTMning yangi nomi: ")
        print("OTM nomi o‘zgartirildi.")

    def edit_group(self):
        self.view_groups()
        index = int(input("Tahrirlanadigan guruh raqami: "))
        group = self.groups[index - 1]

        group.title = input("Yangi guruh nomi: ")
        group.profession = input("Yangi yo‘nalish: ")
        print("Guruh tahrirlandi.")


class ERP:
    def __init__(self):
        self.title = "ERP"
        self.otms = []

    def add_otms(self):
        title = input("OTM nomi: ")
        otm = OTM(title)
        self.otms.append(otm)

    def view_otms(self):
        count = 0
        for item in self.otms:
            count = count + 1
            print(f'{count}. {item.title}')


erp = ERP()


def group_manager(group: Group):
    while True:
        kod = input(
            "1. Talaba qo‘shish\n"
            "2. Talabalarni ko‘rish\n"
            "3. Talabani o‘chirish\n"
            "4. Talabani tahrirlash\n"
            "5. Ortga qaytish\nTanlang:  "
        )
        if kod == "1":
            group.add_student()
        elif kod == "2":
            group.view_students()
        elif kod == "3":
            group.delete_student()
        elif kod == "4":
            group.edit_student()
        elif kod == "5":
            break
        else:
            print("Noto‘g‘ri tanlov!\n")


def otm_manager(otm: OTM):
    while True:
        kod = input(
            "1. Guruh qo‘shish\n"
            "2. Guruhlarni ko‘rish\n"
            "3. Guruhni tahrirlash\n"
            "4. OTM nomini o‘zgartirish\n"
            "5. Guruhni ochish\n"
            "6. Ortga qaytish\nTanlang: "
        )
        if kod == "1":
            otm.add_group()
        elif kod == "2":
            otm.view_groups()
        elif kod == "3":
            otm.edit_group()
        elif kod == "4":
            otm.edit_otm()
        elif kod == "5":
            otm.view_groups()
            index = int(input("Guruh ID: "))
            group = otm.groups[index - 1]
            group_manager(group)
        elif kod == "6":
            break
        else:
            print("Noto‘g‘ri tanlov!\n")


def erp_manager(erp: ERP):
    while True:
        kod = input(
            "1. OTM qo‘shish\n"
            "2. OTMlar ro‘yxati\n"
            "3. OTMni ochish\n"
            "4. Chiqish\nTanlang:  "
        )
        if kod == "1":
            erp.add_otms()
        elif kod == "2":
            erp.view_otms()
        elif kod == "3":
            erp.view_otms()
            index = int(input("OTM ID: "))
            otm = erp.otms[index - 1]
            otm_manager(otm)
        elif kod == "4":
            break
        else:
            print("Noto‘g‘ri tanlov!\n")


erp_manager(erp)
