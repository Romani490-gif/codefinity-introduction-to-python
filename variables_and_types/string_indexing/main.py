grocery_item = "Grilled Chicken Salad"

# Utilize the len() function to find the length of the string
length_of_item = len(grocery_item) 
# Use positive indexing to find the first character of each word
first_char = grocery_item [0] # 'G' from "Grilled"
second_char = grocery_item [8] # 'C' from "Chicken"
third_char = grocery_item [16] # 'S' from "Salad"
# Use  negative indexing to find the last character of each word
# The index is calculated as -1 from the end of the string backwards
last_char1 = grocery_item [-1] # 'd' from "Grilled"
last_char2 = grocery_item [-7] # 'n' from "Chicken"
last_char3 = grocery_item [-15] # 'd' from "Salad"
print(len("grocery_item"))
print("Grilled_CHicken_Salad" [0], [8], [16])
print("Last character of each word:", [-1], [-7], [-15])