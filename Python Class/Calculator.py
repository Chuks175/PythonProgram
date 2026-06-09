print("Calculator Function")

num_1 = input("Value of first number:  ")
valueNum_1 = int(num_1)
print(valueNum_1)

operator = input("enter on of the Operators [+ , -, *, /]:  ")
print(operator)

num_2 = input("Value of second number:  ")
valueNum_2 = float(num_2)
print(valueNum_2)

if operator == "+":
    print(valueNum_1 + valueNum_2)
elif operator == "-":
    print(valueNum_1 - valueNum_2)
elif operator == "*":
    print(valueNum_1 * valueNum_2)
elif operator == "/":
    print(valueNum_1 / valueNum_2)
else: print("error, operator needed")

# math_fu

# print(math_function)