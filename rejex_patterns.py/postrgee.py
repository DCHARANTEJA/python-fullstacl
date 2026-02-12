import psycopg2
conn=psycopg2.connect(
    host="localhost",
    database="school",
    user="postgres",
    password="charan@1911"
)
cur=conn.cursor()
cur.execute(""" create table employee(id int, name varchar(20), salary int); """)
cur.execute("""insert into employee values(1, 'ram',18),(2,'mohan',19); """)
cur.execute(""" select *from employee;""")
rows=cur.fetchall();
for r in rows:
    print(r)
conn.commit()
conn.close()