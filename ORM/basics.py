#import create_engine to connect to the database
from sqlalchemy import create_engine
engine=create_engine("sqlite:////school.db")
#sql lite database
#file name school.db
#will be created if not existed
#table is class row is object and column in variable
print("database connected")

