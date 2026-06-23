def operations():
    print("---------------------")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Remainder")
    print("6.Exit")
    print("---------------------")
    print("")

def add():
    n1=float(input("Enter a number :"))
    n2=float(input("Enter a number :"))
    res=n1+n2
    print("Sum = ",res)

def sub():
    n1=float(input("Enter a number :"))
    n2=float(input("Enter a number :"))
    res=n1-n2
    print("Difference = ",res)

def multiple():
    n1=float(input("Enter a number :"))
    n2=float(input("Enter a number :"))
    res=n1*n2
    print("Product = ",res)

def division():
    n1=float(input("Enter a number :"))
    n2=float(input("Enter a number :"))
    res=n1/n2
    print("Quotient = ",res)

def remainder():
    n1=float(input("Enter a number :"))
    n2=float(input("Enter a number :"))
    res=n1%n2
    print("Remainder = ",res)

isRunning=True
while isRunning==True:
    operations()
    choice=int(input("Enter your choice :"))
    if(choice==1):
        add()
    elif(choice==2):
        sub()
    elif(choice==3):
        multiple()
    elif(choice==4):
        division()
    elif(choice==5):
        remainder()
    else:
        isRunning=False