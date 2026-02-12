""" class Student:
    print("hey this is our first class")
    def __init__(self):
        # print("constructor is called ")
        self.name="rahul"
s1=Student()
print(s1.name) """

""" class student:
    def __init__(self,fullname):
        self.name=fullname
s1=student("AVINASH")
print(s1.name) """
""" class student:
    college_name="lpu"
    def __init__(self,fullname,marks):
        self.name=fullname
        self.marks=marks
s1=student("rahul",12)
s2=student("ravi",90)
print(s1.name+s2.name)
print(s1.college_name+s2.college_name)
print(student.college_name)         """
""" class student:
    totalstudent=0
    def __init__(self,name):
        self.name=name
        student.totalstudent+=1
 """

""" class student:
    def hello(self,babu):
        self.babu=babu
        print(self.babu)

s1 =student()
s1.hello("baabu lake baabu") """
""" class a:
    def fun(self):
        print("this is lpu")

a().fun() """
#create a class student such tht it has object name , and marks and there is a normal method(display) which we should make that will display
""" class khansar:
    def  display(self,name,marks):
        self.name=name
        self.marks=marks
        print("hi",name,"your marks are",marks)
k=khansar()
k.display("ravi",89898)
 """
 #create a class situation in which normal method shows name and marks ands static method shows college name
""" class student:
  college_name="lpu university"
  @staticmethod
  def college():
    print(f"college name is {student.college_name}")
s1=student()
student.college()
      
      """
""" class student:
    def __init__(self,marks):
        self.__marks=marks
    def get_marks(self):
        return self.__marks
    def set_marks(self,new_marks):
        self.__marks=new_marks
s1=student(100)
s1.set_marks(90)
print(s1.get_marks())
 """     
#CREATE a class bank balance where balance is hidden and have to access it using getters like get balance
""" class person:
    def __init__(self,name):
        self._name=name
    def get_name(self):
        return self._name
class student(person):
    def show_name(self):
        print("my name is ",self._name)
s1=student("ravi")
s1.show_name() """
#create a parent class account ,it should have protected variable _balance, constructor should 
# set the balance
# method show balance () should print balance
# saving account which will inherit from account , then create a method add_money()
# add amount to balance and show updated balance 
""" class account:
    def __init__(self,balance):
        self._balance=balance
    def show_balance(self):
        return self._balance
class saving_account(account):
    def add_money(self,amount):
     self._balance=self._balance+amount
     return self._balance
s1=saving_account()
 """
#diamond problem
""" class  grandfather:
   def run(self):
       print("A")
class mother(grandfather):
     def run(self):
      print("b")
class father(grandfather):
     def run(self):
       print("c")
class child(mother,father):
     def run(self):
         print("g")
s1=grandfather()
s1.run()
 """
#polymorphism
""" class baby:
    def speak(self):
        print("bow bow")
class cat:
    def speak(self):
        print("keech keech keech")
a=baby()
b=cat()
a.speak()
b.speak() """
""" a=[1,2,3,4,5,67,8,9,9,7,6,5,4]
b=a
b.append(12)
print(a) """
