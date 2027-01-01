operation=str(input("What type of operation do you want to do? (+,-,*,/^^ or simply ^) "))
if operation == "^^" or "^":
    power=int(input("To what power wloud you like to raise the number? "))
    no3=int(input("Which number wloud you like to raise to a power? "))
    print(f"{no3} to the power of {power} equals {no3**power}.")
else:
    no1=float(input("What is the first number? "))
    no2=float(input("What is the second number? "))
