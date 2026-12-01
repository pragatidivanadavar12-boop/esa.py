product_name ="shoes"
def price(product_name):
  if product_name == "shoes":
    amount = 100
  elif product_name == "clothes":
    amount = 200
  elif product_name == "smartphone":
    amount = 300
  else:
    amount = 400
  return amount
total = price(product_name)
quantity = int(input("Enter quantity: "))
final = quantity * total
print(final)