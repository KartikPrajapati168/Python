menu={
    'Pasta':60,
    'Pulav':70,
    'Salad':80,
    'Burger':90,
    'Pizza':100,
}

order_price=0
while True:
    print("Please order item you want:")
    print("Pasta: Rs60\n")
    print("Pulav: Rs70\n")
    print("Salad: Rs80\n")
    print("Burger: Rs90\n")
    print("Pizza: Rs100\n")
    
    item=input("Enter the food you want to order=")
    
    if item in menu:
        order_price+=menu[item]
    elif item=="exit":
        break
    else:
        print(f"item {item} is not available!")
        
print(f"Your Order total is {order_price}")
