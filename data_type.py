# How to take single input
name = input("enter your name:")
print(f"My Name in {name}")

# a, b =10, 20
# How to take multiple inputs from the user
num1, num2 =map(int, input("Enter two numbers ensuring a space between: ").split())
print(num1+num2)
# By default the input functionconsider any input as a string  
var1 = input("enter something: ")
print(f"The data type of {var1} is ={type(var1)}")

n1 = input("Enter a numer: ")
 
# type conversion/Type casting
n1 = int(n1) 
n2=int(input("Enter a number: "))
n3=float(input("Enter a decmal: "))
print(n1+n2+n3)