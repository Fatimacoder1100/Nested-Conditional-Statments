number = int(input(" Enter a number : "))

if number >= 0:
    print(" This is a positive number. ")
    if number <= 10:
        print(" The number is between 0 and 10. ")
    else:
        print(" The number is greater then 10. ")
else:
    print(" This is a negative number. ")