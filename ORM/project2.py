#  from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, text
# from sqlalchemy.orm import declarative_base, sessionmaker, relationship
# engine = create_engine("sqlite:///libtrack.db", echo=True)
# Base = declarative_base()
# Session = sessionmaker(bind=engine)
# session = Session()
# class Category(Base):
#     __tablename__ = "categories"
#     id = Column(Integer, primary_key=True)   
#     name = Column(String)                  
#     books = relationship("Book", back_populates="category")
# class Book(Base):
#     __tablename__ = "books"
#     id = Column(Integer, primary_key=True)   
#     title = Column(String)                  
#     author = Column(String)                  
#     category_id = Column(Integer, ForeignKey("categories.id"))
#     category = relationship("Category", back_populates="books")
#     borrows = relationship("Borrow", back_populates="book")
# class Borrow(Base):
#     __tablename__ = "borrows"
#     id = Column(Integer, primary_key=True)
#     borrow_date = Column(String)            
#     book_id = Column(Integer, ForeignKey("books.id"))
#     book = relationship("Book", back_populates="borrows")
# class Limit(Base):
#     __tablename__ = "limits"
#     id = Column(Integer, primary_key=True)
#     month = Column(String)                   
#     max_books = Column(Integer)             
# Base.metadata.create_all(engine)

# def add_category():
#     name = input("Category name: ")
#     session.add(Category(name=name))
#     session.commit()

#     print("Category added")


# def add_book():
#     title = input("Book title: ")
#     author = input("Author name: ")
#     category_id = int(input("Category ID: "))
#     session.add(Book(title=title, author=author, category_id=category_id))
#     session.commit()

#     print("Book added")


# def borrow_book():
#     book_id = int(input("Book ID: "))
#     date = input("Borrow date (YYYY-MM-DD): ")
#     session.add(Borrow(book_id=book_id, borrow_date=date))
#     session.commit()
#     print("Book borrowed")

# def update_borrow():
#     bid = int(input("Borrow ID: "))
#     borrow = session.query(Borrow).filter(Borrow.id == bid).first()
#     if borrow:
#         borrow.borrow_date = input("New date: ")
#         session.commit()
#         print("Borrow updated")
#     else:
#         print("Borrow not found")

# def delete_borrow():
#     bid = int(input("Borrow ID: "))
#     borrow = session.query(Borrow).filter(Borrow.id == bid).first()
#     if borrow:
#         session.delete(borrow)
#         session.commit()
#         print("Borrow deleted")
#     else:
#         print("Borrow not found")


# def search_by_date():
#     date = input("Enter date: ")

#     borrows = session.query(Borrow).filter(Borrow.borrow_date == date).all()

#     for b in borrows:
#         print(b.book.title, "-", b.borrow_date)

# def category_report():
#     sql = """
#     SELECT categories.name, COUNT(borrows.id)
#     FROM categories
#     JOIN books ON categories.id = books.category_id
#     JOIN borrows ON books.id = borrows.book_id
#     GROUP BY categories.name
#     """

#     result = session.execute(text(sql))

#     print("\nCategory Wise Borrow Report")
#     for row in result:
#         print(row[0], "→", row[1])


# def set_limit():
#     month = input("Month (YYYY-MM): ")
#     max_books = int(input("Max books allowed: "))

#     session.add(Limit(month=month, max_books=max_books))
#     session.commit()

#     print("Monthly limit set")


# def limit_alert():
#     month = input("Month (YYYY-MM): ")
#     total = session.execute(
#         text("SELECT COUNT(*) FROM borrows WHERE borrow_date LIKE :m"),
#         {"m": f"{month}%"}
#     ).scalar()

#     limit = session.query(Limit).filter(Limit.month == month).first()

#     if limit and total > limit.max_books:
#         print("Borrow limit exceeded")
#     else:
#         print("Within borrow limit")

# while True:
#     print("""
# 1. Add Category
# \n2. Add Book
# \n3. Borrow Book
# \n4. Update Borrow
# \n5. Delete Borrow
# \n6. Search Borrow by Date
# \n7. Category Borrow Report
# \n8. Set Monthly Limit
# \n9. Limit Alert
# \n10. Exit""")

#     choice = input("Choose: ")

#     if choice == "1":
#         add_category()
#     elif choice == "2":
#         add_book()
#     elif choice == "3":
#         borrow_book()
#     elif choice == "4":
#         update_borrow()
#     elif choice == "5":
#         delete_borrow()
#     elif choice == "6":
#         search_by_date()
#     elif choice == "7":
#         category_report()
#     elif choice == "8":
#         set_limit()
#     elif choice == "9":
#         limit_alert()
#     elif choice == "10":
#         break
#     else:
#         print("Invalid choice") 
