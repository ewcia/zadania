class BaseContact():
    def __init__(self, name, number, mail):
        self.name = name
        self.number = number
        self.mail = mail
        

    def contact(self, number=None):
        if number is None:
            number = self.number 
        print(f"Wybieraz numer {number} i dzwonie do {self.name}")

    def __repr__(self):
        return f"Name {self.name}, number {self.number}, email {self.mail}"

    @property
    def label_length(self):
        return len(self.name)
    
        
class BusinesContact(BaseContact):
    def __init__(self, stanowisko, firma, business_number, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.stanowisko = stanowisko
        self.firma = firma
        self.business_number = business_number

    def __repr__(self):
        base = super().__repr__()
        return f"Stanowisko to {self.stanowisko}, firma {self.firma}, numer firmowy {self.business_number} " + base
    
    def contact(self):
        super().contact(self.business_number)

base = BaseContact(name="jan kowalki", number="123456789", mail="jan.kowalski@gmail.com")
business = BusinesContact(name="stefan kowalski", mail="stefan.kowalski@wp.pl", number="123", stanowisko="szef", firma="drutex", business_number="234567891")
base.contact()
business.contact()
print(base.label_length)

from faker import Faker

def create_contacts(rodzaj, ilosc):

    fake = Faker()
    cards = []

    for i in range(ilosc):
        if rodzaj == "base":
            cards.append(BaseContact(
                name=fake.name(), 
                number=fake.phone_number(), 
                mail=fake.email()))
        elif rodzaj == "business":
            cards.append(BusinesContact(
                name=fake.name(),
                mail=fake.email(),
                number=fake.phone_number(),
                business_number=fake.phone_number(),
                stanowisko=fake.job(),
                firma=fake.company()))
        
    return cards
    
print(create_contacts("business", 3))
              

