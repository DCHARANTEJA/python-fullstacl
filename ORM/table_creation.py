#import declarative base
#import create_engine to connect to the database

#sql lite database
#file name school.db
#will be created if not existed
#table is class row is object and column in variable
print("database connected")


from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
engine=create_engine("sqlite:///school.db")
#create base class
base = declarative_base()
#base will be parent of all models
class student(base):
    __tablename__="students"#Actual table name in the database = students
    id=Column(Integer,primary_key=True)
    name=Column(String)
    age=Column(Integer)
    course=Column(String)
    """ Session is used to
insert data
fetch data
update / delete data """
#create all tables defined using the base
base.metadata.create_all(engine)
session=sessionmaker(bind=engine)
session=session()
s1=student(id=1,name="rahul",age=20,course="python")
s2=student(id=2,name="karan",age=21,course="java")
session.add(s1)
session.add(s2)
session.commit()
students=session.query(student).all()
for i in students:
    print(i.id,i.name,i.age,i.course)
