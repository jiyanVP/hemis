import json


class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email


contact1 = Contact('asilbek', '998936073399', 'asilbek@gmail.com')
contact2 = Contact('Humoyun', '998942159555', 'humoyun@gmail.com')


def from_line(line: str):
    name, phone, email = line.strip().split("|")
    return Contact(name, phone, email)


def save_file(s, filename="contacts.txt"):
    with open(filename, "w") as f:
        for c in s:
            f.write(f"{c.name}|{c.phone}|{c.email}\n")


def load_from_file(filename="contacts.txt"):
    contacts = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()

                if not line:
                    continue

                name, phone, email = line.split("|")
                contacts.append(Contact(name, phone, email))

    except:
        pass

    return contacts

    """Tepadagi funksiya chat gpdan olingan!!!!!"""


def view_contacts(s: list):
    for item in s:
        print(f"name: {item.name} phone: {item.phone} email: {item.email}")


def add_contact(s: list):
    import re

    son = r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
    emm = r'[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+'
    ism = r'^[A-Za-zÀ-ÖØ-öø-ÿʻʼ‘’`‘-]+(?: [A-Za-zÀ-ÖØ-öø-ÿʻʼ‘’`‘-]+)*$'

    name = input("Name:")
    if not re.match(ism, name):
        print("===Ism notogri kritilgan===")
        return

    phone = input("Telefon raqam:")
    if not re.match(son, phone):
        print("===Raqam notogri kiritilgan===")
        return

    email = input("Email:")
    if not re.match(emm, email):
        print("===Email notogri kritilgan===")
        return

    print("<<Kontakt muvaffaqiyatli qoshildi>>")
    kontaktt = Contact(name, phone, email)
    s.append(kontaktt)
    save_file(s)


def contact_update(s: list):
    view_contacts(s)

    cont_emm = input("\nO'zgartirish kritmoqchi bolgan kontaktingizni emailini kriting>>")

    contact = None

    for item in s:
        if item.email == cont_emm:
            contact = item
            break

    if contact is None:
        print("Bunday email yoq")
        return

    print("==Email topildi, yangi malumotlarni kritishingiz mumkin==")

    new_name = input(f"Yangi ism ({contact.name}): ")
    new_phone = input(f"Yangi nomer {contact.phone}: ")
    new_email = input(f"Yangi email {contact.email}: ")

    if new_name:
        contact.name = new_name
    if new_phone:
        contact.phone = new_phone
    if new_email:
        contact.email = new_email

    save_file(s)
    print("===Yangi malumotlar  qoshildi===")


def delete_contact(s: list):
    kontakt_number = input("Ochirmoqchi bolgan kontaktingizni raqamini kriting:")

    for item in s:
        if item.phone == kontakt_number:
            s.remove(item)
            save_file(s)
            print(">>Kontakt ochirildi>>")
            return

    print(">>Bunday kontakt topilmadi>>")


def contact_manager(s: list):
    while True:
        kod = input(
            f" 1.Kontakt tahrirlash \n 2.Kontakt qoshish \n 3.Kontaktlarni korish \n 4.Kontaktni ochirish \n 5.Tizimdan chiqish")

        if kod == "1":
            contact_update(baza)
        elif kod == "2":
            add_contact(baza)
        elif kod == "3":
            view_contacts(baza)
        elif kod == "4":
            delete_contact(baza)
        elif kod == "5":
            print("<<Siz tizimdan chiqdingiz>>")
            break


baza = load_from_file()
contact_manager(baza)


