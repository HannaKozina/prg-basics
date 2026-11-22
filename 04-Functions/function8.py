def shop(price, discount_percent):
    final_discount = (price *discount_percent)/100
    final_price = price - final_discount
    return final_price


if __name__ == '__main__':
    print(shop(100, 20))