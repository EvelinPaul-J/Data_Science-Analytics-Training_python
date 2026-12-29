class Wallet:
    def __init__(self,balance):
        self.__balance=balance
    @property
    def balance(self):
        return self.__balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            return True
        return False
    def withdraw(self,amount):
        if amount>0 and amount<=self.__balance:
            self.__balance-=amount
            return True
        return False
w=Wallet(100)
rejected=[]
operations=[("withdraw",70),("deposit",20),("withdraw",60),("deposit",0)]
for i,(op,amount) in enumerate(operations,1):
    if op=="deposit":
        result=w.deposit(amount)
    else:
        result=w.withdraw(amount)
    if not result:
        rejected.append(i)
print("Rejected:",rejected)
print("Balance:",w.balance)