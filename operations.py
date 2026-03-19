# Importing different files
import readfile
import writefile
import datetime
# Function to generate a unique invoice filename using prefix, unique ID, and current timestamp

def generate_invoice_filename(prefix, uniquevalue):
    # Function to handle the purchasing process
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S%f")
    return f"{prefix}_{uniquevalue}_{timestamp}.txt"

def purchase(uniquevalue):
    while True:
        list2d = readfile.readFile()
        print("Which of the following products do you want to purchase?")
        for i, item in enumerate(list2d):
            print(f"{i}: {item[0]}")

        choice = input("Enter the index of the product you want to purchase: ")
        try:
            index = int(choice)
            product_name = list2d[index][0]
        except (ValueError, IndexError):
            print("Invalid choice.")
            continue

        quantity_input = input("Enter the quantity to purchase: ")
        try:
            quantity = int(quantity_input)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Invalid quantity.")
            continue
            # Update the quantity of the product in the list

        list2d[index][2] = str(int(list2d[index][2]) + quantity)
        # Prepare invoice content with product name, quantity, and date

        date_str = datetime.datetime.now()
        vatAmount = float(int(list2d[index][1])*quantity*(10/100))
        invoicestr = f"Name: {product_name}, Quantity: {quantity},VatAmount: {vatAmount}, Date: {date_str}"
        print("------ INVOICE --------")
        print(invoicestr)
            # Generate unique filename and write invoice to file
        invoice_filename = generate_invoice_filename("invoicePurchase", uniquevalue)
        with open(invoice_filename, 'w') as file:
            file.write(invoicestr + '\n')
            # Save the updated product list back to the file

        updatedlist = [','.join(item) for item in list2d]
        finalstring = '\n'.join(updatedlist)
        writefile.change(finalstring)
                # Ask user if they want to make another purchase

        againchoice = input("Do you want to purchase more? (yes/no): ").lower()
        if againchoice != 'yes':
            break
# Function to handle the selling process, including a "buy 2, get 1 free" offer

def sell(uniquevalue):
    # Dictionary to track purchases for the free item offer
    hintersdict = {}

    while True:
        list2d = readfile.readFile()
        print("Which of the following products do you want to sell?")
        for i, item in enumerate(list2d):
            print(f"{i}: {item[0]}")
            hintersdict.setdefault(item[0], 0)

        choice = input("Enter the index of the product you want to sell: ")
        try:
            index = int(choice)
            product_name = list2d[index][0]
            quantity_available = int(list2d[index][2])
        except (ValueError, IndexError):
            print("Invalid choice.")
            continue

        quantity_input = input("Enter the quantity to sell: ")
        try:
            quantity = int(quantity_input)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Invalid quantity.")
            continue
# Apply "buy 2, get 1 free" promotion logic
        total_quantity = quantity
        free_items = 0
        if hintersdict[product_name] + quantity >= 3:
            free_items = (hintersdict[product_name] + quantity) // 3
            total_quantity += free_items
            hintersdict[product_name] = (hintersdict[product_name] + quantity) % 3
            if free_items > 0:
                print(f"You got {free_items} item(s) for free!")
                # Check if there is enough stock
                
        if quantity_available < total_quantity:
            print(f"Not enough stock to sell {total_quantity}. Available: {quantity_available}")
            continue

        # Update stock in the product list
        list2d[index][2] = str(quantity_available - total_quantity)
        # Prepare invoice with product name, quantity (including free items), and date

        date_str = datetime.datetime.now()
        vatAmount = float(int(list2d[index][1])*quantity*(13/100))
        invoicestr = f"Name: {product_name}, Quantity: {quantity} (+{free_items} free), Date: {date_str}"
        print("------ INVOICE --------")
        print(invoicestr)
        # Generate invoice file and write invoice data

        invoice_filename = generate_invoice_filename("invoiceSell", uniquevalue)
        with open(invoice_filename, 'w') as file:
            file.write(invoicestr + '\n')
    # Save the updated product list back to the file

        updatedlist = [','.join(item) for item in list2d]
        finalstring = '\n'.join(updatedlist)
        writefile.change(finalstring)
        # Ask user if they want to sell another product

        againchoice = input("Do you want to sell more? (yes/no): ").lower()
        if againchoice != 'yes':
            break
