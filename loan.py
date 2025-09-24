# a simple loan qualification test program

#   name:         Owuor Zephania Ulare
#   reg:          PA106/G/29218/25
#   description:  This program checks if a person qualifies for a loan based on their age and income.

age = int(input("Enter your age: "))
income = float(input("Enter your monthly income: "))

if age >= 21 and income >= 21000:
    print("You qualify for the loan.")
else:
    print("You do not qualify for the loan.")
