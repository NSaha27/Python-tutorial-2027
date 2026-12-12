# create a program to generate an invoice of a product sale

product_name = "Motorola Moto G35"
product_price = 20000
rate_of_discount = 20
tax_rate = 18

discount = product_price * rate_of_discount / 100
net_product_price = product_price - discount
tax_amount = net_product_price * tax_rate / 100
total = net_product_price + tax_amount

print("Invoice")
print("=================================")
print(f"Product:\t{product_name}")
print("=================================\n")
print(f"Gross amount:\t   Rs.{product_price}")
print(f"Discount:\t(-)Rs.{discount}")
print("---------------------------------")
print(f"Net amount:\t   Rs.{net_product_price}")
print(f"Tax (@{tax_rate}%):\t(+)Rs.{tax_amount}")
print("=================================")
print(f"Total cost:\t   Rs.{total}")
print("=================================")
