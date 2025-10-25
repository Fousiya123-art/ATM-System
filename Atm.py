class ATM:
    def __init__(self,AccHldr,pin,bal=0):
        self.AccHolder=AccHldr
        self.pin=pin
        self.balance=bal
    def check_Bal(self,entered_pin):
        if entered_pin == self.pin:
            print("Balance is:",self.balance)
        else:
            print("Wrong PIN")
    def Deposit(self,amount,entered_pin):
        if entered_pin == self.pin:
            self.balance+=amount
            print("Deposit is:",amount)
        else:
            print("Wrong PIN")
    def withdraw(self,amount,entered_pin):
        if entered_pin == self.pin:
            if amount <= self.balance:
               self.balance-=amount
               print("Withdrawn :",amount)
            else:
                print("Insufficient balance")
        else:
            print("Wrong PIN")

    def ResetPin(self,old_pin,new_pin):
        if old_pin==self.pin:
            self.pin=new_pin
            print("Reset PIN is:",new_pin)
        else:
            print("old pin was Wrong!!")
atm1=ATM("Alen",9847,2000)
atm1.check_Bal(9847)
atm1.Deposit(2000,9847)
atm1.withdraw(1000,9847)
atm1.ResetPin(9847,3210)
atm1.check_Bal(3210)







