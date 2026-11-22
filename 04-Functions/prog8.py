import function8

shop_item = int(input("Enter item's price: "))
item_discount = int(input('Enter discount : '))

print(function8.shop(shop_item, item_discount))

print(f"An item with a price{shop_item} and a discount of {item_discount} costs {function8.shop(shop_item, item_discount)}")