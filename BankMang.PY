#BANK MANAGEMENT SYSTEM

class Bank:
    def __init__(self,name,age,ph_no,balance,acc_no, pin):
        self.name = name

        self.age = age
        self.ph_no = ph_no

        self.balance = balance
        self.acc_no = acc_no

        self.pin = pin


    def details(self):
        print("===========BANK USER DETAILS ==========")
        print(self.name ,self.age ,self.ph_no ,self.balance)

        print("======THANK====" \
        "====FOR VISITING====")


    def withdraw(self,amount):
        if amount <= self.balance:
            amount -= self.balance


            print("withdraw sucessfully completed")
        else:
            print("unsufficient amount")
    def deposite(self,amount,ac_no):
        if ac_no == self.acc_no:
            amount += self.balance


            print("deposited sucessfully")
        else:
            print("user authentication is failed")
    def ATM(self,pin):
        if self.pin  == pin:
            print("Enter how much money")


        else:
            print("INNCORRECT PIN TRY AGAIN")
    


Details = Bank("sinu",18,7671930879,10000,987654321,143143)
Details.details()

Details.withdraw(12000)

Details.deposite(10000,287654321)

Details.ATM(123123)



     
