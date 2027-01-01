operation=str(input("What type of operation do you want to do? (+,-,*,/^^) "))
if operation == "^^":
    power=int(input("To what power would you like to raise the number? "))
    no3=int(input("Which number would you like to raise to a power? "))
    print(f"{no3} to the power of {power} equals {no3**power}.")
else:
    no1=float(input("What is the first number? "))
    no2=float(input("What is the second number? "))
    no4=float(no1+no2)
if operation in ("+","-"):
    print("It's simple math you can do this in your head too")
    if operation == "+":
         print(f"{no1} plus {no2} equals {no1+no2} ")
    else:
         plusminus=str(input("Do you want the final results of your equation to be positive? (y/n) "))
         if plusminus == "y" and no1>no2:
             print(f"{no1} minus {no2} is {no1-no2} ")
         elif plusminus == "y" and no1<no2:
              no1,no2=no2,no1
              print(f"{no1} minus {no2} is {no1-no2} ")
         elif plusminus == "n" and no1>no2 :
            no1,no2=no2,no1
            print(f"{no1} minus {no2} is {no1-no2} ")
         elif plusminus == "n" and no1<no2 :
            print(f"{no1} minus {no2} is {no1-no2}")
         else:
             print("Answer is 0")
elif operation == "*":
     print(f"{no1} times {no2} equals {no1*no2}")
else:
    if no4 == no1 or no2 :   #if i add no1 and no2 together and the number that i get is equal with no1 or no2 that means one of them is 0
        print("You can't divied with zero")
    else:
        print(f"{no1} divieded with {no2} equals {no1/no2}")