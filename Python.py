# Importing different files
import readfile
import writefile
import operations
# Function to display all products from the file


def displayData():
    list2d = readfile.readFile()
    for i in list2d:
        name = i[0]
        stock = i[1]
        price = i[2]
        brand = i[3]
        print(f"Name: {name}")
        print(f"Price: {price}")
        print(f"Stock: {stock}")
        print(f"Brand: {brand}")
        print('')
      # Function to add a new product


def add_product():
    name = input('Enter the name of product-')
    stock = input('Enter the stocks available-')
    price = input('Enter the price of product-')
    brand = input('Enter the brand of product-')
    new_product = name+','+stock+','+price+','+brand
    # Append the new product to the file
    writefile.writeFile(new_product)

   # A counter used to generate unique invoice filenames
uniquevalue = 0
while True:
   # Display menu options
    print('choose an option')
    print('1.display')
    print('2.add')
    print('3.purchase')
    print('4.Sell')
    print('5.Exit')
    choosed_option = input('Enter an option')
# Increment unique value for each operation (used in invoice filenames)
    uniquevalue += 1

# Perform actions based on user choice
    if (choosed_option == '1'):
        displayData()
    elif (choosed_option == '2'):
        add_product()
    elif (choosed_option == '3'):
       # Call purchase function from operations module
        operations.purchase(uniquevalue)
    elif (choosed_option == '4'):
       # Call sell function from operations module
        operations.sell(uniquevalue)
   # Exit the program
    elif (choosed_option == '5'):
        break
    else:
       # Handle invalid input
        print('You choosed wrong option')
