for i in range(5):
    print("Simple calculator")
    print("operation you want to perform: ")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modules")

    choice=input("enter choice(1-5): ")
    num1=float(input("enter first number= "))
    num2=float(input("enter second number= "))

    if choice=='1':
        result=num1+num2
        print("Output:",result)
    elif choice=='2':
        result=num1-num2
        print("Output:",result)
    elif choice=='3':
        result=num1*num2
        print("Output:",result)
    elif choice=='4':
        result=num1/num2
        print("Output:",result)
    elif choice=='5':
        result=num1%num2
        print("Output:",result)
    else:
        print("chose the correct operation")

    action =input("Do you want to perform operation?(yes/No)")
    if action=='yes':
            continue
    
    else:
            print("calculator closed")
            break

