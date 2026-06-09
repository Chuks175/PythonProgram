print("welcome to the interest calculator")

principal = input("How Much do you want to lend?  ")
int_principal = int(principal)
principal_type = type(principal)
print(principal_type)

var = 10
int_var = float(var)
print(int_var)
type(int_var)
print(type(int_var))

rate = input ("input your rate?  ")
int_rate = int(rate)
print(int_rate)
time = input ("how long?  ")
int_time = int(time)
print(principal_type)


interest = ( principal * time * rate ) / 100

print(interest)

