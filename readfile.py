# Function to read data from 'Product.txt' and return it as a 2D list
def readFile():
    # Open the file in read mode
    file = open('Product.txt', 'r')
    data = file.read()
    # Split the string into lines using newline
    each_line_of_data = data.split('\n')
    list2d = []
    for i in each_line_of_data:
        part = i.split(',')
        list2d.append(part)
        # Return the complete 2D list of product data
    return list2d