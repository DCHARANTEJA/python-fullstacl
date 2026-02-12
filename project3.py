""" start
load the old expences from the file
show menu
1.add expense
2.view expense
3.total expense 
4.exit selects one opinion
function runs
save data 
repeat
"""
""" load_data=reads old expences from file 
save data - saves expenses from file
add expense - take new expense
view expense - shows all expense
total expense - calculates total
main - controls the whole program
"""
expnses=[]
#load data
def load_data():
    global expnses
    try:
        file=open(file_name,"r")
        lines=file.readlines()
        file.close()
        for line in lines:
            line=line.strip()
            amount,category,note=line.split(",")
            expense={
                "amount":int(amount),
                "category":category,
                "note":note
            }
