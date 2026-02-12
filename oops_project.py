""" class bankaccount:
    def __init__(self,acc_no,name,balance):
        self.acc_no=acc_no
        self.name=name
        self._balance=balance
    def deposit(self,amount):
        self._balance+=amount
        return self._balance
    def withdraw(self,amount):
        if amount<=self._balance:
          self._balance-=amount
          return self._balance
        else:
            return "insufficient balance"
    def get_balance(self):
        return self._balance
    def calculate_intrest(self):
        pass
class savingaccount(bankaccount):
    def calculate_intrest(self):
      intrest=self._balance*0.04
      return intrest
class currentaccount(bankaccount):
    def calculate_intrest(self):
        return 0
class bankapp:
    def __init__(self):
        self.account=None
    def create_account(self,acc_no,name,balance,acc_type):
        if acc_type=="savings":
            self.account=savingaccount(acc_no,name,balance)
        else:
            self.account=currentaccount(acc_no,name,balance)
        return "Account created successfully"
    def deposit_money(self,amount):
        return self.account.deposit(amount)
    def withdraw_money(self,amount):
        return self.account.withdraw(amount)
    def check_balance(self):
        return self.account.get_balance()
    def get_intrest(self):
        return self.account.calculate_intrest()
a=bankapp()
print(a.create_account(1,"charan",80000,"savingaccount"))
print(a.deposit_money(5000))
print(a.withdraw_money(499))
print(a.check_balance())
print(a.get_intrest())
 """
""" 
the system should calculate salary fro different types of employees
using all oops concepts
employee-abstract class
full time employee - child class
part time employee - child class
slalry - encapsulated data
payroll system - controller(HAS-A)
output-
Employee created
salary:50000
employee created
salary:4000

 """

""" class employee:
    def __init__(self,emp_id,name):
        self.emp_id=emp_id
        self.name=name
    def calculatesalary(self):
        pass
class fulltimeemployee(employee):
    def __init__(self, emp_id, name,monthly_salary):
        super().__init__(emp_id, name)
        self.monthly_salary=monthly_salary
        #encapsulation because salary is protected
    def calculatesalary(self):
        return self._monthly_salary
class parttimeemployee(employee):
    super().__init__(emp_id,name,hours_worked,rate_per_hour):
    self._hours_worked=hours_worked
    self._rate_per_hour=rate_per_hour
    def calculate_salary(self):
        return self._hours_worked*self._rate_per_hour
class payrollapp:
    def __init__(self):
    

 """