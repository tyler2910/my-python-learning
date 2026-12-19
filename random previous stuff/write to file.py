name = str(input("What is your name?"))
address = str(input("Enter your address."))
phone = int(input("Enter your phone number."))
toppings = str(input("What toppings would you like?"))
pqty = int(input("How many?"))

filename = name + ".txt"
pprice = 7.99
ptotal = pqty * pprice

drink = str(input("Would you like a drink?"))
dprice = 2.99

if drink == "yes":
    dqty = int(input("How many?"))
    dtotal = dprice * dqty
else:
    dtotal = 0

sprice = 3.99
side = str(input("Would you like a side of Chips or Coleslaw?"))
if side == "chips" or side == "coleslaw":
    sqty = int(input("How many?"))
    stotal = sprice * sqty
else:
    stotal = 0

total = dtotal + stotal + ptotal

myfile = open(filename , "w")
myfile.write("Order: ")
myfile.write("\n Pizza: " + toppings + str(pprice))
myfile.write("\n Drink: " + drink + str(dprice))
myfile.write("\n Sides: " + side + str(sprice))
myfile.write("\n Total: " + str(total))
myfile.write("\n Customer Details:")
myfile.write("\n Name:" + name)
myfile.write("\n Address:" + address)
myfile.write("\n Phone Number:" + str(phone))
