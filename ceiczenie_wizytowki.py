class Card:
    def __init__(self, name, lastname, mail, stanowisko):
        self.name = name
        self.lastname = lastname
        self.mail = mail
        self.stanowisko = stanowisko


my_list = [Card(name="jan", lastname="kowalski", mail="jak.kowalski@wp.pl", stanowisko="szef"), 
           Card(name="janek", lastname="rowalski", mail="jak.rowalski@wp.pl", stanowisko="wiceszef"),
           Card(name="janusz", lastname="towalski", mail="jak.towalski@wp.pl", stanowisko="wicewiceszef"), 
           Card(name="janon", lastname="powalski", mail="jak.powalski@wp.pl", stanowisko="szefuńcio"),
           Card(name="janik", lastname="lowalski", mail="jak.lowalski@wp.pl", stanowisko="szefisław")]
for word in my_list:
    print(f"{word.name} {word.lastname}: {word.mail}")