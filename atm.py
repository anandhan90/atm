balance=5000
def bal():
    print ("balance amount:",balance)
    
def deposit ():
    global balance 
    a=int(input ("Enter deposit amount:"))
    balance+=a
    print ("new balance:", balance)

def withdraw():
    global balance 
    b=int(input ("Enter withdraw amount:"))
    if balance<b:
        print ("insufficient amount ")
    else:
        balance -=b
        print ("new balance:", balance)
        
pin=int(input ("Enter your pin:"))
if pin==1234:
    while True:
        print ("ATM menu: ")
        print ("1.balance")
        print ("2.deposit")
        print ("3.withdraw")
        print ("4.Exit")
        c=int(input ("Enter your choice:"))
        if c==1:
            bal()
        elif c==2:
            deposit ()
        elif c==3:
            withdraw ()
        elif c==4:
            print ("thank you using atm")
            break
        else:
            print ("invalid option ")
else:
    print ("invalid pin")