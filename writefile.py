# Function to append a new product to the 'Product.txt' file
def writeFile(new_product):
# Open the file in append mode so existing data isn't overwritten
    file = open('Product.txt', 'a')
    file.write('\n'+new_product)
    # Function to overwrite the contents of 'Product.txt' with new data

def change(new_product):
     file = open('Product.txt', 'w')
# Write the new content to the file (used to update the entire file)
     file.write(new_product)
