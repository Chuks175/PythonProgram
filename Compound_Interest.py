

principal = float(input("Enter the principal: "))
currency = str(input("Enter the currency(N or U)Naira or USD: "))
Naira = int(currency == "N")
USD = int(currency == "U")
n_times = int(input("Enter the number of times: "))
rate = float(input("Enter the rate in %: "))
duration = int(input("Enter the duration in years: "))

compound_interest = principal * (1 + rate / n_times) ** (n_times * duration)
#compound_interest = (principal * ((1 + (rate / n_times))) ** (n_times * duration)

A = float(compound_interest * principal)

if currency == "U":
    #USD = int(currency == "U")
    U = 1348
    USD_A = A / U
    print("Your compound interest is: ", USD_A)
    print (f"Your compound interest iN USD: USD{USD_A:.2f}")

else:
    print (currency == 'N')
    print ("your compound interest is : ",'NGX' f"{A:.2f}")