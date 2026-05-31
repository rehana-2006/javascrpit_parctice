class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def get_deposit(self,amount):
        self.balance=self.balance+amount
        return "name:" ,self.name , "balance:" ,self.balance

    def get_withdraw(self,amount):
        if self.balance>=amount:
            self.balance=self.balance-amount
            return "balance:" ,self.balance
        else:
            return "Your withdrawal is denied"
        
    def show_balance(self):
        return "name: ", self.name , "balance:" ,self.balance

    def transfer(self,amount,to_account):
        self.get_withdraw(amount)
        to_account.get_deposit(amount)

account1=BankAccount("Rehana", 1000)
account2=BankAccount("prijil", 500)
print(account1.get_deposit(500))
print(account1.get_withdraw(1700))
print(account1.show_balance())
print(account2.show_balance())

print(account1.transfer(300,account2))
