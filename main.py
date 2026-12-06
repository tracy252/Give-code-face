#Prepaid electricity calculator
print("Welcome to goldencupcakes electricity prepaid calculator")
meter_number = int(input("What is your metre number? "))
Purchase_amount = int(input("How much would you like to buy?"))
# Prepaid calculator.
Watt_rate = 0.5
Total_watt_purchased = Purchase_amount * Watt_rate
if Purchase_amount < 30:
    print(" Minimum top-up threshold not reached")
else :
    print("You may proceed with payment. Meter number,'",meter_number,"will recieve,",Total_watt_purchased,"Watts,for GHS",Purchase_amount)

                       
