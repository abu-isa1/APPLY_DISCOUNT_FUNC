def apply_discount(price,discount):

    price_int = isinstance(price,int)
    price_float = isinstance(price,float)

    if not price_int and not price_float:
        return "The price should be a number"

    discount_int = isinstance(discount,int)
    discount_float = isinstance(discount,float)

    if not discount_int and not discount_float:
        return "The discount should be a number"

    if price <=0:
       return "The price should be greater than 0"
    
    if discount <0 or discount > 100:
        return "The discount should be between 0 and 100"

    if (price_int or price_float) and (discount_int or discount_float) and price >0 and discount >0 or discount<=100:

        final_price = price * (1-discount/100)
        
        return (final_price)
    
