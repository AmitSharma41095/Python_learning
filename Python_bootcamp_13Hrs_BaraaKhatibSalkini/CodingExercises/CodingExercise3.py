print("-----------------------------------------------------------------------------------------")
print("                                       Data Types")
print("-----------------------------------------------------------------------------------------")

# Combine text and numbers
# Once a month, the warehouse counts the boxes on every shelf. The warehouse manager 
# wants one report line per shelf, with the shelf code and the value of its stock.

# What you get in the starter code:
# aisle: the letter of the aisle, as text
# shelf_number: the number of the shelf, as text, so a leading zero stays
# boxes: how many boxes are on the shelf
# box_price: the price of one box in euros

# Your task:
# Create shelf_code: the aisle followed by the shelf number, with nothing in between, like A07.
# Create stock_value: the price of all the boxes on the shelf.
# Print one line exactly like the example.
# The tests also try other values, so build every result from the given variables.

# The tests also try other values here, so keep these four lines.
aisle = "A"
shelf_number = "07"
boxes = 15
box_price = 3.5

# Your code below: shelf_code and stock_value, then print the report line.
shelf_code = aisle + shelf_number
stock_value = boxes*box_price

print(f"Shelf {shelf_code} holds {boxes} boxes worth {stock_value} euros")

#Output:
# Shelf A07 holds 15 boxes worth 52.5 euros