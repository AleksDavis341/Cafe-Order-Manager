import os

cart = []
taxRate = 0.095 
discountCode = "STUDENT10"
discountRate = 0.10       
discountUsed = False

# Extra Features/Things different about my code:
# I used tuples instead of 3 lists. I used different function names. I added a pause function for readability and user experience.
# I put cart average and most expensive item in viewcart.

def mainMenu():
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Checkout")
    print("5. Quit")

    mainMenuChoice = int(input("Enter your choice (1-5): "))
    return mainMenuChoice

def welcomeBanner():
    print("\n")
    print("Welcome to Cool Beans Cafe!")
    print("---------------------------")
  
def addItem(name, qty, price):
    item = (name, qty, price)
    cart.append(item)
    print(f"Added {qty} x {name} at ${price:.2f} each")

def addItemMenu():
    name = input("Enter item name or type Back to return to main menu: ").capitalize()
    if name == "Back":
        return False
    
    while True:
        try:
            qty = int(input("Enter Quantity: "))
            if qty <= 0:
                print("quantity must be greater then 0 please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. please enter a valid quantity.")

    while True:
        try:
            price = float(input("Enter price: "))
            if price < 0:
                print("Price must be a valid number equal to or greater than 0.")
                continue
            
            price = round(price, 2)
            break
        except ValueError:
            print("Please enter a valid price.")

    addItem(name, qty, price)
    print("Item added!")
    return True
 
def removeItem(name):
    for i, item in enumerate(cart):
        if item[0] == name:
            qty = item[1] - 1
            if qty <= 0:
                cart.pop(i) 
                print(f"{name} removed.")
            else:
                cart[i] = (item[0], qty, item[2])
                return
            
        print("Item not found in cart.")

def removeItemMenu():
    while True:
        if cart != []:
            for item in cart:
                print(f"Item: {item[0].strip()}, qty: {item[1]}, price: ${item[2]:.2f}\n ")    
            name = input("Enter item name to remove or type BACK to return to main menu: ").capitalize()
            if name == "Back":
                    return False
            else:
                removeItem(name)
                clearScreen()
        else:
            print("Your cart is empty. ")
            return False

def checkout():
    global discountUsed
    if not cart:
        print("Your cart is empty.")
        return
    
    subTotal = computeSubTotal()
    discountAmount = 0 

    code = input("Enter discount code (Or press enter to skip): ").strip().upper()
    if code == discountCode and not discountUsed:
        discountAmount = subTotal * discountRate
        discountedSubTotal = subTotal - discountAmount 
        discountUsed = True
        print(f"Discount applied: ${discountAmount:.2f}")
    elif code == discountCode and discountUsed: 
        print("Discount code already used in this session.")
    else: 
        print("No discount applied. ")

    
    print("-------------------")
    print("Your Items: ")
    for name, qty, price in cart:
        item_total = computeItemTotal((name, qty, price))
        print(f"{qty} x {name} @ ${price:.2f} each = ${item_total:.2f}")

    print("-------------------------------")
    if code == discountCode:
        print(f"Discount applied: - ${discountAmount:.2f}\n ")
        print(f"New cart subtotal: ${discountedSubTotal:.2f}")
        print(f"Added tax: ${discountedSubTotal * taxRate:.2f}")
        print(f"Total after tax: ${discountedSubTotal + (discountedSubTotal * taxRate):.2f}")

    else:
        print("No discount applied. ")    
        print(f"Cart subtotal: ${subTotal:.2f}")
        print(f"Tax: ${subTotal * taxRate:.2f}")
        print(f"Total after tax: ${subTotal + (subTotal * taxRate):.2f}")

    while True:
        checkoutInput = input("Are you ready to checkout? Y/N: ").strip().upper()
        if checkoutInput == "Y":
            paymentTypeInput = input("Are you paying with Cash or Card?: ").strip().upper()
            if paymentTypeInput == "CASH":
                cart.clear()
                print("Thank you for visiting Cool Beans Cafe. Come again soon!")
                return True
            elif paymentTypeInput == "CARD":
                cart.clear()
                print("Processing Payment... ")
                print("Approved")
                print("Thank you for visiting Cool Beans Cafe. Come again soon!")
                return True
            else:
                print("Invalid choice please type Card or Cash")
        elif checkoutInput == "N": 
            print("Okay. Returning to menu.")
            return False 
        else:
            print("Invalid choice please type Y or N")
            continue

def computeItemTotal(item):
    name, qty, price = item
    return qty * price 

def computeSubTotal():
    total = 0.0 
    for name, qty, price in cart:
        item_total = qty * price 
        total += item_total
    return total

def averageOfCart():   
    count = 0
    for item in cart:
        count += item[1]

    if count == 0:
        return 0
    
    return computeSubTotal()/count

def mostExpensiveItem():
    mostExpensiveItem = 0
    for item in cart:
        if item[2] > mostExpensiveItem:
            mostExpensiveItem = item[2]
    return mostExpensiveItem

def viewCart(): 
    if not cart:
        print("Your cart is empty.")
        return
     
    print("\n---------- Your Cart ----------")
    for name, qty, price in cart:
        item_total = computeItemTotal((name, qty, price))
        print(f"{qty} x {name} @ ${price:.2f} each = ${item_total:.2f}")

    print("-------------------------------")
    print(f"Cart Subtotal: ${computeSubTotal():.2f}\n")
    print(f"Your average item cost is ${averageOfCart():.2f}.")
    print(f"Your most expensive item is ${mostExpensiveItem():.2f}")

def clearScreen():
    if os.name == "nt":
        os.system("cls")

def pause(msg = "Press enter to continue..."):
    input(msg)
    
def main(): 
    mainMenuLoopFlag = True
    mainMenuChoice = 0

    while(mainMenuLoopFlag):
        try:
            clearScreen()
            welcomeBanner()  
            mainMenuChoice = mainMenu()
            clearScreen()

            if(mainMenuChoice == 1):
                addItemMenu() 
                pause()
                
            elif mainMenuChoice == 2:
                viewCart()
                pause()

            elif mainMenuChoice == 3:
                removeItemMenu()
                pause()
            
            elif mainMenuChoice == 4:
                checkout()
                pause()
                    
            elif mainMenuChoice == 5:
                print("Thank you for using Cool Beans Cafe Order Manager!")
                break

            else:
                print("Invalid choice, please enter a number 1-5. ")
                pause()
            

        except ValueError:
            print("Invalid choice, please enter a number 1-5. ")
            pause()

main()

            






