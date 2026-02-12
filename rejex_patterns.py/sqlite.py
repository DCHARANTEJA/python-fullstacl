"""
DDL - data definition language,,create alter drop truncate rename
dcl - data control language 
GRANT SELECT, INSERT ON students TO user1;
REVOKE INSERT ON students FROM user1;
Common Permissions

SELECT – read data

INSERT – add data

UPDATE – modify data

DELETE – remove data             \




ALL – full access
dml data manipulation language--insert select update delete
dql - data query language , used to fetch query




 """




""" connection1 = sqlite3.connect("Bank.db")
print("DataBase Created")
cur = connection1.cursor()
print("Cursor created")
""" cur.execute("CREATE TABLE employee(id INTEGER ,name TEXT ,salary INTEGER)""") 
# cur.execute("""INSERT INTO employee VALUES(1,"Hardik",89333)""")
# cur.execute("""INSERT INTO employee VALUES(2,"Rohit",90000)""")
# cur.execute("""INSERT INTO employee VALUES(3,"Rahul",120000)""")
# cur.execute("""SELECT * FROM employee""")
# rows = cur.fetchall()
# for i in rows:
#     print(i)
# connection1.commit()
# connection1.close()
# import sqlite3 """

# connect=sqlite3.connect("bank.db")
# cur=connect.cursor()
# cur.execute("""create table employee(id int,name text)""")
# cur.execute("""insert into employee values(12,"charan")""")
# rows=cur.fetchall() this creates a list of tuples 




"""
connection1 = sqlite3.connect("school.db")                      # connect = to connect to database
print("database connected")
connection1.close()                                             # close = to close database

"""

"""
connection1 = sqlite3.connect("school.db")
cur = connection1.cursor()                                      # cursor = to run sql
print("cursor created")
connection1.close()
"""

"""
connection1 = sqlite3.connect("school.db")
cur = connection1.cursor()
# cur.execute(""CREATE TABLE student (id INTEGER,name TEXT ,marks INTEGER)"")
# cur.execute(""DROP TABLE student"")
connection1.commit()
connection1.close()
"""


"""
connection1 = sqlite3.connect("school.db")
cur = connection1.cursor()
cur.execute(""INSERT INTO student values(1,"Hardik",78)"")            
cur.execute(""INSERT INTO student values(2,"Rohit",87)"")
cur.execute(""INSERT INTO student values(3,"Rahul",97)"")
connection1.commit()
connection1.close()
"""

"""
connection1 = sqlite3.connect("school.db")
cur = connection1.cursor()
cur.execute(""select * from student"")
rows = cur.fetchall()
for i in rows:
    print(i)
connection1.commit()
connection1.close()

"""

