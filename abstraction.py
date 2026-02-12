#abstraction
""" defines rules
show what to do
hide how to do 
uses a big problem
abstract class only method name is present and no body , it will be completed bt child class
base=parent, derived=child
 """
""" class payment:
    def pay(self,amount):
        pass
class upi(payment):
    def pay(self,amount):
        print("payed using upi",amount)
s1=upi()
s1.pay(20) """
""" class address:
    def __init__(self,city):
        self.city=city
    def show_address(self):
        print("city:",self.city)
#student class
class student:
    def __init__(self,name,city):
        self.name=name 
        #composition:
        #creating object of address class inside student class
        self.address=address(city)
    def show_student(self):
        print("name:",self.name)
        #using object of another class
        self.address.show_address()
s=student("karan","delhi")
s.show_student() """




