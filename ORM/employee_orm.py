from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy import ForeignKey
#step1
engine=create_engine("sqlite:///company.db")
#step2
base=declarative_base()
#step3
#step3
class employee(base):
    __tablename__="employees"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    age=Column(Integer)
    department=Column(String)
#step4
base.metadata.create_all(engine)
#step5
Session=sessionmaker(bind=engine)
session=Session()
e1=employee(name="nobita",age=14,department="collector")
e2=employee(name="dekisuki",age=15,department="peon")
session.add(e1)
session.add(e2)
session.commit()
#step6
employees=session.query(employee).all()
for i in employees:
    print(i.id,i.name,i.age,i.department)
employees=session.query(employee).filter_by(id=1).first()
employees.name="Gian"
session.commit()
print("employee updated")
employees=session.query(employee).all()
for i in employees:
    print(i.id,i.name,i.age,i.department)
emp=session.query(employee).filter(employee.id==1).first()
if emp:
    session.delete(emp)
session.commit()
employees=session.query(employee).all()
for i in employees:
    print(i.id,i.name,i.age,i.department)
import os
print(os.getcwd())
print("above is path of database")
stu=session.query(student).filter(student.age>20).all()
for i in stu:
    session.delete(i)
    session.commit()
""" .l()-->all employees should present
.rst()-->first employee in the list
one_or_more()->
to perform desc and asc, from sqlalchemy import dsc,asc
session.query(User).order_by(User.age.asc()).all()
session.query(User).order_by(User.age.desc()).all()
session.query(User).limit(5).all()
filter_by only for == condition, and filter for >,>=,<,<= , != everything 
 """
""" class student(base):
    __tablename__="departments"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    age=Column(Integer)
    students=relationship("student",back_populate="departments")

class student(base):
    __tablename__="students"

    id=Column(Integer,primary_key=True)
    name=Column(String)


    
    department_id=Column(Integer,ForeignKey("department.id"))
    department=relationship("department",back_populates="students") """
""" 
add_category()--.add books category
add_book()-->adds new book
borrow_book()-->borrow a book
update_borrow()-->update borrow date
search_by_date()-->find borrowed books by date
categorey_report()-->count borrowed books per catogery
set_limit()-->set monthly borrow limit
limit_alert()-->check if limit exists
 """