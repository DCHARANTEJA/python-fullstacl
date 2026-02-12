# marks =[10,20,30,40,50,23 ,425, 45, 42, 52, 25, 2, 2,532,42,56 ,23, 4, 5,6, 2,35 ,32,14, 54,35, 6,5 ,345678,7654,3 ,7, 65,4 ,56,76, 54,3]
#makrs.pop()
#marks.sum()
#a.max()
#a.insert(1,23)


# marks.remove(20)
# marks.reverse()
# print(marks)
# print(len(marks))
# marks.sort(reverse=True)
# print(marks)
# marks.append(99)
# print(marks)
# c=["ctr","tpt","pgw"]
# c.append(5)
# print(c)
# days=('monday', 'tuesday', 'thursday','monday')
# B=('ONE ITEM',)
# print(days[3])
# (A , B, C, D)=days
# print(A)
# print(B)
# print(C)
# for i in days:
#     print(i,"eferf")
# c=days*2
# c=days+B

# print(days.count('monday'))
# print(days.index('monday'))
#discart() show no error while remove show error if not present
#k={1,3, 2,4,5}
# k.update([3,4 ,45])
# print(k)
#l={4, 3, 5, 5, 1, 3, 2,0, 4, 3,2,4 }
# print(k.union(l))
# print(k.intersection(l))
# print(l.issubset(k))
#pop() function in set removes random element
#student ={"name":"rahul","age":21,"city":"delhi","course":"python"}
# print(student)
# print(student["name"])
# print(student.get("age"))
# print(student.keys())
# print(student.values())
# print(student.items())
# student["gender"]="male",if present update , or add
# student.pop("city")
# student.popitem()
# fake=student.copy()
# print(fake)
# cup={"c":4,"d":5}
# student.update(cup),merge
# print(student)
#student.update({"age":70,"gender":"mary"}) U CAN ADD NEW VALUES HERE ALSO

# print(student)


#DICTIONARY
"""
student = {"Name":"Hardik","Age":19,"City":"Haldwani","Course":"BTECH"}

print(student['Name'])                  #TO ACCESS SPECIFIC VALUE IN DICT WITH ERROR IF NOT FOUND

dict2 = student.copy()                  #TO COPY THE DICT
print(student)

print(student.get("Course"))            #TO ACCESS SPECIFIC VALUE IN DICT WITHOUT ERROR

print(student.keys())                   #TO DISPLAY KEYS IN DICT

print(student.values())                 #TO DISPLAY VALUES IN DICT

print(student.items())                  #TO DISPLAY ALL ITEM PRESENT IN DICT

student.update({"Age":46 ,"Course":"Django"})           #TO MAKE CHANGES IN DICT
print(student)

student["age"]=21                   #TO UPDATE KEY VALUE IN DICT
print(student["age"])

student.pop("City")                 #DELETE SPECIFIC ITEM
print(student)

student.popitem()                   #TO DELETE LAST INSERTED ITEM
print(student)

print(len(student))                 #LENGTH OF DICT

dict2.update(student)               #TO MERGE DICT
print(dict2)

student.clear()                     #TO DELETE EVERYTHING IN DICT
print(student)

"""
# from traceback import print_tb

# CONTACT BOOK MINI PROJECT:
"""
contact = {}

while True:
    print("\n-------CONTACT BOOK------------")
    print("1 ADD CONTACT")
    print("2 VIEW CONTACT")
    print("3 SEARCH CONTACT")
    print("4 DELETE CONTACT")
    print("5 EXIT")

    choice = input("Enter Your choice: ")

    if(choice=="1"):
        name = input("Enter Name: ")
        phone = input("Enter contact: ")
        contact[name] = phone
        print("Contact added successfully!! ")

    elif(choice=="2"):
        if contact:
            print("\nSAVED CONTACT: ")
            for name,phone in contact.items():
                print(name,":",phone)
        else:
            print("No contact found")

    elif(choice=="3"):
        name = input("Enter name to Search: ")
        if name in contact:
            print("Phone number:",contact[name])
        else:
            print("NO contact found")

    elif(choice=="4"):
        name = input("Enter the name you want to delete: ")
        if name in contact:
            del contact[name]
            print("Contact Deleted")
        else:
            print("Contact not found")

    elif(choice=="5"):
        print("THANK YOU FOR USING CONTACT BOOK")
        break

    else:
        print("INVALID CHOICE")


"""

# STUDENT SEARCH BOOK

"""student={}

while True:
    print("\n--------- STUDENT BOOK---------------")
    print("1 ADD STUDENT")
    print("2 VIEW ALL STUDENT")
    print("3 SEARCH STUDENT")
    print("4 DELETE STUDENT")
    print("5 EXIT")

    choice = input("Enter Your Choice: ")

    if(choice=="1"):
        name = input("Enter name: ")
        roll = input(("Enter Roll Number: "))
        student[name] = roll
        print("Student Added Successfully")
    elif(choice=="2"):
        if student:
            print("ALL STUDENTS ")
            for name,roll in student.items():
                print(name,":",roll)
        else:
            print("No Student Found")
    elif(choice=="3"):
        name = input("Enter name to search : ")
        if name in student:
            print("Roll Num = ",student[name])
            print("Student found")
        else:
            print("No student found")
    elif(choice=="4"):
        name = input("Enter name to delete: ")
        if name in student:
            del student[name]
            print("Student deleted Successsfully")
        else:
            print("No Student Found")
    elif(choice=="5"):
        print("Thank for using student book")
        break
    else:
        print("Invalid Choice")"""

# s="        python programming"
# print(s)
# print(s.strip())
#print(s.split())
# b="abdijwefijifjir p p p p p p p p p pppp"
# p="3408349038493UU"
# print(b.isalpha())
# print(p.isdigit())
# print(b.count("b"))
# print(s.startswith(" "))
# print(s.endswith("ramming"))
# print(p.lower()),p.find("letter or wrod")
# print(s.upper()),isalnum-check only is alphabets and numbers,
# s[::-1]
# print(s[14:0:-1])
# print(s[::1])
# s="madam"
# if(s[::1]==s[::-1]): print("its a palindrome")
# s="eoinrwoqdkfnoisedfkngoewir re gwerwjngherjfn"
# result=""
# for a in s:
#     if a in "aeiou":
#      result+="*"
#     else:result+=a

# print(result)
#file=open("data.txt","mode->r,w,a")
# file=open("students.txt","w")
# file.write("Name: Rahul \n")
# file.write("course : python")
# file.close()
# file=open("students.txt","r")
# data = file.read()
# print(data)
# file.close()
# with open("students.txt","r") as file:
#     data = file.read()
#     print(data)
# Mode	Existing content	New data
# "a"   	Preserved	        Added at end
# "w" 	Deleted         	Overwritten
# file=open("students.txt","a")
# file.write("marks: 90\n")
# file.close()
#lines = file.readline() one line
# #lines = file.readlines() read all lines
#for number of data = file.read(), words=data.split,,len(words)
#for characters len(data)
#data.replace("rahul","charan")
# try:
#     # risky code
# except:   (exception)
#     # runs if error occurs
# try:
#     file=open("movies.txt","r")
#     print(file.read())
# except FileNotFoundError:
#     print("File Not Found ")
# finally:
#     print("program ends")
# k= list(map(int,input().split()))
# print(k)
#number=[1,23,4,4,234,234,24,23]
""" t=0 #for sum
for i in number:
    t+=i
print(number) """
""" nums= [1,2,2,3,4,4,4,5,6,6,6,7,8,8,854,7653]
unique=[]
for i in nums:
  if i not in unique:
    unique.append(i)
print(unique) """
""" number=tuple(number)
number=set(number)
number=list(number)
d=dict.fromkeys(number,0),if u dont give any value it will be null Value
print(d)
print(number) """
""" ZeroDivisionError- When you divide any number with @ --> print(10/8)

ValueError when you give wrong value to a function --> num-int("abc")
 TypeError- when u perform an operation between different data types --> print(5+"abc")

IndexError- when u access a wrong index --> 1st-[10,20,30].....print(1st[5])

KeyError- when u access a missing key in a dictionary --> students={"name": "Rahul", "age":29 print(student["marks
    FileNotFoundError-when python not able to find data in your pc """
""" try:
    x=int(input("enter number"))
    print(10/x)
except  ZeroDivisionError:
    print("cannot be zero")
except ValueError:
    print("only numbers")
else:
    print("no error found")
finally:
    print("mission successful") """
""" age=int(input())
if age<18:
    raise ValueError("Age must be 18 or above for vote")
print("you can vote")
 """

#  class AgeError(Exception):
#     pass

# age = int(input())

# if age < 18:
#     raise AgeError("Age must be 18 or above")

# print("Eligible")
#REVERSE A LIST
#METHOD 1 -----------> USING INBUILT REVERSE FUNCTION
'''
lst = [1,2,3,4,5]
list.reverse()
print(list)
'''
#METHOD 2------> USING SLICING
'''
lst = [1 , 2,3,4,5,6]
print(lst[::-1])
'''

#REMOVE DUPLICATE FROM A LIST



#CREATE A TUPLE AND exchange 2 AND 3 elements
#METHOD 1-----> SWAPPING
'''
tup = (1,2,3,4,5)

temp = tup[1]               #SWAPPING OF TWO ELEMENT
tup[1] = tup[2]
tup[2] = temp

print(tup)
'''

#METHOD 2-------> CONVERTING TUPLE TO LIST
'''
tup = (1,2,3,4,5)
lst = list(tup)
lst[1] , lst[2] = lst[2] ,lst[1]
tup = tuple(lst)
print(tup)
'''

#CONVERTING TUPLE TO LIST, vice versa
'''
tup = (1,2,3,4,5)
print(type(tup))

lst = list(tup)                 #TUPLE TO LIST
print(type(lst))

tup2 = tuple(lst)               #LIST TO TUPLE
print(type(tup2))

'''

# CONVERTING LIST TO SET AND VICE VERSA--------------->>> We use this to remove  duplicate element
"""
lst = [1,2,3,4,5,22,2,2,5,1]

st = set(lst)                   #list TO set
print(st)
print(type(st))

lst = list(st)                  #set TO list
print(lst)
print(type(lst))

"""


#CONVERTING DICTIONARY TO SET and VICE VERSA

'''
dict = {"hardik":12 , "rohit":13 , "rahul":14}
print(dict)

st1 = set(dict)                         #DICT(KEYS) TO SET
print(st1)


st = set(dict.values())                 #DICT(VALUES) TO SET
print(st)


st2 = set(dict.items())                 #DICT(key,value) to SET
print(st2)

'''

# SET TO DICT
'''
s2 = {'a', 'b', 'c'}

d = dict.fromkeys(s2)
print(d)

s = {1, 2, 3}

d = dict.fromkeys(s,s2 )
print(d)
'''


#---------------------------------------------------------------------------------------------------------------------------#


#EXCEPTION HANDLING IN PYTHON:

'''

THERE ARE 3 TYPES OF MAIN ERROR
1  SYNTAX ERROR
2  RUNTIME ERROR
3  LOGICAL ERROR

1 SYNTAX ERROR:  error occurs due to wrong syntax

2 RUNTIME ERROR : error occurs while program is running
 TYPE : 

| Error             | Cause              |
| ----------------- | ------------------ |
| ZeroDivisionError | Divide by zero     |
| ValueError        | Invalid value      |
| TypeError         | Wrong data type    |
| IndexError        | Index out of range |
| KeyError          | Key not found      |
| FileNotFoundError | File missing       |

            
3 LOGICAL ERROR : error run without error but output is wrong   

'''

"""
try:
    risky code
except:
    runs if error occursi

"""

# TRY, ERROR WITH DIFFERENT TYPE OF ERRORS
"""
try:
    x = 1000
    y =10
    print(x/y)
except ZeroDivisionError:
    print("0 error occured")
except ValueError:
    print("wrong value")
except RuntimeError:
    print("runtime")
except TypeError:
    print("its type error")
except IndexError:
    print("Index error")
except FileNotFoundError:
    print("No file found")
except:
    print("error")

"""

#TRY, EXCEPT, ELSE :
"""
try:
    a = 10
    b = 0
    print(a/b)
except ZeroDivisionError:
    print("error 0")
else:                                       #ONLY RUNS IF NO ERROR
    print("good")
"""

#TRY, EXCEPT, FINALLY:
"""
try:
    print(10/0)
except ZeroDivisionError:
    print("0 error")
finally:
    print("Program completed")              #RUNS EVERYTIME NO MATTER THERE IS ERROR OR NOT

"""


#------------------------------------------------------------------------------------------------------------------------#


# CREATING OWN ERROR ---------------->>>> USING RAISE
"""
age = int(input("Enter the age = "))

if age<18:
    raise ValueError("kam umar wala dur rahe")
else:
    print("u are eligible")
"""
""" 

balance = 500
withdraw = int(input("enter withdraw = "))
if withdraw> balance:
    raise LowBalanceError("balance is low")
else:
    print("Withdraw completed ")
 """

""" try:
    print("Outer try block")

    try:
        print(int("abc"))  # error here
    except ValueError:
        print("Inner except: ValueError occurred")

except:
    print("Outer except executed")
 """
""" for i in range(3):
    print(1)
else:
    print("done") #runs after completion of loop
 """
