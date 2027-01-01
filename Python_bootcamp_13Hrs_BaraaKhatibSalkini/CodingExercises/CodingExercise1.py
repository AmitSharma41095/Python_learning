# Print a report with variables
# A nightly script on a Windows server saves the new order and invoice files and copies them to the 
# team folder. The data team lead wants a three-line report of where the files went.

# What you get in the starter code:
# order_files: how many order files the script saved
# invoice_files: how many invoice files the script saved

# Your task:
# Create total_files: the order files and the invoice files together.
# Print three lines exactly like the example. The folders are always the same, and the numbers come
# from the variables.
# The tests also try other values, so build every result from the given variables.

order_files = 12
invoice_files = 5

# Your code below: total_files, then the three lines of the report.
total_files = order_files+invoice_files
print("Saved",order_files ,"order files in C:\\temp\\new_orders")
print("Saved",invoice_files,"invoice files in C:\\temp\\new_invoices")
print("Copied",total_files,"files to C:\\Users\\data_team")