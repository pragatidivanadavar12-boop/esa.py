product_name ="shoes"
def price(product_name):
  if product_name == "shoes":
    amount = 100
  elif product_name == "clothes":
    amount = 200
  elif product_name == "smartphone":
    amount = 300
  elif product_name=="bluetooth":
    amount=400
  elif product_name=="speaker":
    amount=500
  return amount
total = price(product_name)
quantity = 2
final = quantity * total
print(final)