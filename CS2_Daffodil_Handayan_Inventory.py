answer= str (input("Good day, User!!! Do you want to use the inventory (YES OR NO)?"))
while answer != "YES":
    if answer == "NO":
        print ("Just say yes, ho!")
        answer= str (input("Good day, User!!! Do you want to use the inventory (YES OR NO)?"))
    
    else:
        print ("Girl, bye")
        answer= str (input("Good day, User!!! Do you want to use the inventory (YES OR NO)?"))
products= []
price= []

print ("[1] Add Product")
print ("[2] Display all products")
print ("[3] Update a price")
print ("[4] Search for a product")
print ("[5] Exit")

choice = int (input ("Enter your choice:"))
while choice != 1 and choice != 2 and choice != 3 and choice != 4 and choice != 5:
    print ("Invalid choice, please try again")
    choice = int (input("Enter your choice:"))

while choice == 5:
    user_wants = str(input("Do you really wanna exit the program (YES OR NO)"))
    while user_wants != "YES" and user_wants != "NO":
        print ("INVALID")
        user_wants = str(input("Do you really want to exit the program (YES OR NO)?"))
    if user_wants == "YES":
        exit()
    break
length= len(products)

while length == 0:
    while choice != 1:
        print ("Add products first!")
        print ("[1] Add product")
        print ("[2] Display all products")
        print ("[3] Update a price")
        print ("[4] Search for a product")
        print ("[5] Exit")
        choice= int(input("Enter your choice:"))
    while choice == 5:
        user_wants = str(input("Do you really want to exit the program (YES OR NO)?"))
        while user_wants != "YES" and user_wants != "NO":
            print ("INVALID")
            user_wants = str (input("Do you really want to exit the program (YES OR NO)?"))
            if user_wants == "YES":
               exit()
    break
def adding_product ():
    product_name= str(input("Enter product name:"))
    product.append(product_name)
    product_price= int (input("Enter product price:"))
    while product_price <=0:
            print ("INVALID")
            product_price = int(input("Enter product price:"))
    prices.append(product_price)
    return product_name and product_price
    adding_product()
    length= len (products)
while length !=0:
    print ("[1] Add product")
    print ("[2] Display all products")
    print ("[3] Update a price")
    print ("[4] Search for a product")
    print ("[5] Exit")
    choice= int(input("Enter your choice:"))
    while choice == 5:
        user_wants = str(input("Do you really want to exit the program (YES OR NO)?"))
        while user_wants != "YES" and user_wants != "NO":
            print ("INVALID")
        user_wants = str (input("Do you really want to exit the program (YES OR NO)?"))
        if user_wants == "YES":
            exit()
    break
if choice == 1:
    adding_product()
elif choice == 2:
    def numbering_display ():
        for i, (item1, item2) in enumerate (zip(products, prices), start=1):
            print (i, ".", item1,"-", item2)
        return
    numbering_display()
elif choice== 3:
    def count_update ():
        item_name= str (input("Enter item name to update the price:"))
        x =products.count(item_name)
        indexofproduct_updateprice = products.index(item_name)
        newprice= int (input("Enter new product price:"))
        while newprice <= 0:
            print ("INVALID")
            newprice = int(input("Enter new product price:"))
        prices[indexofproduct_updateprice]= newprice
        print("DONE")
        return
    count_update()
elif choice == 4:
    def search_product():
        item_name1= str(input("Enter item name:"))
        y= products.count(item_name1)
        while y == 0:
            print("NOT FOUND")
            item_name1= str(input("Enter item name:"))
            y= products.count(item_name1)
        indexofproduct_search= products.index(item_name1)
        print(products[indexofproduct_search],"-", prices [indexofproduct_search])
        return
    search_product()
    
