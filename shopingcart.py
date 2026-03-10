# Shopping Cart Program

# Available products in the store
products = {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Mobile", "price": 20000},
    3: {"name": "Headphones", "price": 2000},
    4: {"name": "Keyboard", "price": 1500},
    5: {"name": "Mouse", "price": 800}
}

# Cart dictionary
cart = {}

# Function to display products
def display_products():
    print("\nAvailable Products")
    print("-------------------")
    for pid, details in products.items():
        print(pid, "-", details["name"], ": ₹", details["price"])

# Function to add item to cart
def add_to_cart():
    display_products()
    pid = int(input("Enter product ID to add: "))
    if pid in products:
        qty = int(input("Enter quantity: "))
        
        if pid in cart:
            cart[pid] += qty
        else:
            cart[pid] = qty
        
        print("Item added to cart!")
    else:
        print("Invalid product ID")

# Function to remove item
def remove_item():
    pid = int(input("Enter product ID to remove: "))
    
    if pid in cart:
        del cart[pid]
        print("Item removed from cart")
    else:
        print("Item not in cart")

# Function to update quantity
def update_quantity():
    pid = int(input("Enter product ID: "))
    
    if pid in cart:
        qty = int(input("Enter new quantity: "))
        cart[pid] = qty
        print("Quantity updated")
    else:
        print("Item not in cart")

# Function to view cart
def view_cart():
    print("\nYour Cart")
    print("-------------------")
    
    total = 0
    
    for pid, qty in cart.items():
        name = products[pid]["name"]
        price = products[pid]["price"]
        subtotal = price * qty
        
        print(name, "| Price:", price, "| Qty:", qty, "| Subtotal:", subtotal)
        
        total += subtotal
    
    print("Total Amount: ₹", total)

# Main program
while True:
    print("\nShopping Cart Menu")
    print("1. View Products")
    print("2. Add Item to Cart")
    print("3. Remove Item")
    print("4. Update Quantity")
    print("5. View Cart")
    print("6. Checkout")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        display_products()
    elif choice == 2:
        add_to_cart()
    elif choice == 3:
        remove_item()
    elif choice == 4:
        update_quantity()
    elif choice == 5:
        view_cart()
    elif choice == 6:
        view_cart()
        print("Thank you for shopping!")
        break
    elif choice == 7:
        print("Exiting program...")
        break
    else:
        print("Invalid choice")