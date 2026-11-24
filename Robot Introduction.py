
class Robot:

    def __init__(self, model, name, battery):

        self.model = model

        self.name = name

        self.battery = battery




    def introduction(self):

        print("I am", self.name)

        print("My Model number is", self.model)

        print("My battery percentage right now is", self.battery)



    def charge(self):

        charged_amount = int(input("Give a charging amount in percentage "))

        total_charge = self.battery + charged_amount

        if total_charge > 100:
            total_charge = self.battery
            print("Charge percentage  cannot be above 100 ")
            charged_amount = int(input("Give a charging amount in percentage "))

        else:
            total_charge = self.battery + charged_amount
            

        self.battery = total_charge

        print("Now my battery charge percentage is", total_charge)


tom = Robot("GQ67698123DIUOKMNCTYWZ", "Tom", 39)

jerry = Robot("HJVBXMOTEUGD676981254400KPLQ", "Jerry", 67)


tom.introduction()

print()

tom.charge()

print()

print()

jerry.introduction()

print()


jerry.charge()
































































