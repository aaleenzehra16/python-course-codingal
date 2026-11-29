#shopping discount calculator

#part1:retry loop
valid=False
while not valid:
    #input and caluculations
    try:
        bill=float(input("enter the total bill amount"))
        percentage_discount=float(input("enter the percentage discount."))
        people=int(input("enter the total number of people."))
        discount=(percentage_discount/100)*bill
        after_discount=bill-discount
        amount_per_person=after_discount/people
    #error handling
    except ValueError:
        print("invalid,please type numbers only!")
    except ZeroDivisionError:
        print("invalid, people cannot be 0.")
    #else and finally
    else:
        print("the final bill is",after_discount)
        print("each person pays",amount_per_person)
        valid=True
    finally:
        print("attempt finished!")