"""add_category()--.add books category
add_book()-->adds new book
borrow_book()-->borrow a book
update_borrow()-->update borrow date
search_by_date()-->find borrowed books by date
categorey_report()-->count borrowed books per catogery
set_limit()-->set monthly borrow limit
limit_alert()-->check if limit exists
 """
from sqlalchemy import create_engine,Column,Integer,String,ForeignKey
from sqlalchemy.orm import declarative_base,sessionmaker,relationship

#database connections
engine=create_engine("sqlite:///libtrack.db")
base=declarative_base()
Session=sessionmaker(bind=engine)
session=Session()
class Category(base):
    __tablename__="categories"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    books=relationship("Book",back_populates="category")
class Book(base):
    __tablename__="books"
    id=Column(Integer,primary_key=True)
    title=Column(String)
    author=Column(String)
    category_id=Column(Integer,ForeignKey("categories.id"))
    Category=relationship("Category",back_populates="books")
    borrows=relationship("Borrow",back_populates="books")
class Borrow(base):
    __tablename__="borrows"
    id=Column(Integer,primary_key=True)
    borrow_date=Column(String)
    borrow_id=Column(Integer,ForeignKey("books.id"))
    books=relationship("Book",back_populates="borrows")
class Limit(base):
    __tablename__="limits"
    id=Column(Integer,primary_key=True)
    month=Column(String)
    max_books=Column(Integer)
    def add_categoty():
    name=input("category name: ")
    session.add((Category(name=name)))
    session.commit()
def add_book():
    title=input("book title: ")
    author=input("author name: ")
    Category_id=int(input("category id: "))
    #create book object
    session.add(Book(title=title,author=author,Category_id=Category_id))
    session.commit()
def borrow_book():
    book_id=int(input("Book id: "))
    date=input("borrow date (YYY-MM-DD):")
    #create borrow record
    session.add(Borrow(book_id=book_id,borrow_date=date))
    session.commit()
    print("book borrowed")
def update_borrow():
    bid=int(input("bowwor id: "))
    #find borrow record
    borrow=session.query(Borrow).filter(Borrow.id==bid).first()
    if borrow:
        borrow.borrow_date=input("new date: ")
        session.commit()
        print("borrow updated")
    else:
        print("borrow not found")

def delete_borrow():
    bid=int(input("borrow id: "))
    borrow=session.query(Borrow).filter(Borrow.id==bid).first()
    if borrow:
        session.delete(borrow)
        print("borrow deleted")
    else:
        print("borrow not found")
def search_by_date():
    date=input("enter date:")
    borrows=session.query(Borrow).filter(Borrow.borrow_date=True)
     