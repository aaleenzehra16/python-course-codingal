#the function calculator
valid=False
while not valid:
    try: 
        num1=int(input("enter a number."))
        num2=int(input("enter a number."))
    except ValueError:
        print("that is not a number.")
    print("choose an operation")
    choice=input("enter 1 for add, enter 2 for subtract, enter 3 for multiply, enter 4 for divide")
    if choice == "1":
        def add(num1,num2):
            return num1 + num2
        result=add(num1,num2)
        print("the result is:",result)
    elif choice == "2":
        def subtract(num1,num2):
            if num1>num2:
                return num1 - num2
            else:
                return num2 - num1
        result=subtract(num1,num2)
        print("the result is:",result)
    elif choice == "3":
        def multiply(num1,num2):
            return num1*num2
        result=multiply(num1,num2)
        print("the result is:",result)
    elif choice == "4":
        try:
            def divide(num1,num2):
                return num1/num2
            result=round(divide(num1,num2),0)
            print("the result is",result)
        except ZeroDivisionError:
            print("error!")