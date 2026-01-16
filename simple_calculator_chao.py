# Introduction

print(" ")

print("This is my simple calculator, welcome!")

print(" ")

# Variables

numberOne = int(input("Choose your first number: "))
numberTwo = int(input("Choose your second number: "))

print(" ")

formOfMath = (input("Do you want me to add, subtract, multiply, or divide these numbers? "))

# Print Statements

print(" ")

if formOfMath == "add":
    print("I will now add "+ str(numberOne)+ " and "+ str(numberTwo)+ " Together.")
    print("The sum of your two numbers is "+ str(numberOne+ numberTwo)+ ".")

if formOfMath == "subtract":
    print("I will now subtract "+ str(numberOne)+ " and "+ str(numberTwo)+ ".")
    print("The difference between your two numbers is "+ str(numberOne- numberTwo)+ ".")

if formOfMath == "multiply":
    print("I will now multiply "+ str(numberOne)+ " and "+ str(numberTwo)+ ".")
    print("The product of your two numbers is "+ str(numberOne* numberTwo)+ ".")

if formOfMath == "divide":
    print("I will now divide "+ str(numberOne)+ " by "+ str(numberTwo)+ ".")
    print("The quotient of your two numbers is "+ str(numberOne/ numberTwo)+ ".")

print(" ")