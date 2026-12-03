#bill and seating helper

#creating the bill function
def total_bill(bill_amount,tip_perc):
    total=round(((tip_perc/100)*bill_amount)+bill_amount,2)
    return total
#calling the function with positional arguments
total_cost=total_bill(150,20)
print("please pay $",total_cost)

#create a recursive function
def seating_arrangements(guests):
    "this is a recursive function which calculates the number of seating arrangements for the guests"

#base case
    if guests == 0 or guests ==1:
        return 1

#recursive case
    else:
        return guests*seating_arrangements(guests-1)

#access the docstring
print(seating_arrangements.__doc__)

#display seating arrangements results
print("seating arrangement for 1 guest:",seating_arrangements(1))
print("seating arrangements for 2 guests:",seating_arrangements(2))
print("seating arrangements for 3 guests:",seating_arrangements(3))
print("seating arrangements for 5 guests:",seating_arrangements(5))