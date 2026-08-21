'''#loop control statement
Break 
Continue 
Pass'''

'''#Break Example of Prime Number 

lower = int(input("Enter lower range: "))
upper = int(input("Enter upper range: "))

for i in range(lower, upper + 1):
    for  j in range(2,i):
        if i % j == 0: #Check divisibility from 2 to i-1
            break
    else:
        print(i)
'''         
#Continue Example 

for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)

#Continue Example Ecommerce 

# Suppose we are calculating the total bill for items in a cart
# Items with a price of 0 mean 'out of stock' and should be skipped

cart_prices = [250, 0, 100, 450, 0, 300]

total_bill = 0

for price in cart_prices:
  if price == 0:
    print('item out of stock, skipping')
    continue
  total_bill = total_bill + price

print('total bill is', total_bill)


#Pass Example
for i in range(1,10):
  pass #future ma rakhiney logic ko lagi rakhiney ,currently yo loop ma kunai logic chaina vaney pass use garincha