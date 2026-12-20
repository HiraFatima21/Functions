def price_after_discount(price,discount=10):
   discount_amount=price*discount/100
   final_price = price -discount_amount
   
   
   return final_price
print(price_after_discount(2000),price_after_discount(2000, 25)) 