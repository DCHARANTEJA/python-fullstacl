#ATM SIMULATOR
""" load_data  load old balance and pin 
save_data saves current data 
check_balance show balance 
deposit_money adds money
withdraw_money removes money
change_pin updates pin 
main controls program
 """
file_name="atm_data.txt"
balance=1000 #global variable that stores money
pin="1234" #pin is a global variable that stores atm pin
#load data
def load_data():
    #global keyword allows us to modify outside the function
    global balance, pin
    try: 
        file=open(file_name,"r")
        lines=file.readlines()
        file.close()
        pin=lines[0].strip()
        #second liines contains balance
        balance=int(lines[1].strip())
    except:
        #pass means do nothing
        #program use default balance and pin
        pass
def save_data():
    #opening a file in the write mode
    file=open(file_name,"w")
    #write a pin into the file and go to next line
    file.write(pin+"\n")
    #write balance as string
    file.write(str(balance))
    file.close()
def deposit_money():
    #global allows change original balance
    global balance
    try:
        amount=int(input("enter amount to deposit: "))
        balance=balance+amount
        #save updated balance to the file
        save_data()
        print("money deposited successfully")
    except:
        print("please enter number only")
#withdraw money
def withdraw_money():
    global balance
    try:
        amount=int(input("enter the amount u want to withdraw: "))
        if amount>balance:
            print("insufficient balance!")
        else:
            balance=balance-amount
            save_data()
            print("please collect your cash")
    except:
        print("please enter number only")
#change  pin
def change_pin():
    global pin
    #ask user for old pin
    old_pin=input("enter the old pin:")
    #check if old pin matches 
    if old_pin==pin:
        new_pin=input("enter ur new pin ")
        pin=new_pin
        save_data()
        print("pin changed successfully")
    else:
        print("incorrect pin")

#MAIN PROGRAM
def main():
    #load data when program starts
    load_data()
    #ask user to enter a pin
    user_pin=input("enter the pin: ")
    #if pin is wrong stop the porgram
    if user_pin!=pin:
        print("incorrect pin")
        return 
    while True:
        print("\n-------ATM MENU-------")
        print("1. Check Balance")
        print("2. Deposit money")
        print("3. withdraw money")
        print("4. change pin")
        print("5. exit")
        choice =input("enter your choice")
        if choice=="1":
           print("your balance is :",balance)
        elif choice=="2":
          deposit_money()
        elif choice=="3":
         withdraw_money()
        elif choice=="4":
           change_pin()
        elif choice=="5":
           print("thank u for using ATM")
           break
        else :
            print("invalid") 
  
main()