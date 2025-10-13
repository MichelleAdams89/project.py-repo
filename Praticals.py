#Create appropriate Variables for Item name, the price 
#and how many you have in stock
item_name="Mobile Phone"
price=2500
Inventory=12
Is_in_Inventory=True
print(item_name,price,Inventory)


#Arcade Day Pass Tracker — Challenge Steps
# 1) Create variables to store:
#    - customer name
#    - number of passes
#    - tokens per pass
#    - price per pass
#    - tokens required per game
#
# 2) Calculate:
#    - total tokens
#    - total cost
#    - games available  (use 'floor division' to get a whole number)
#
# 3) Print a summary with:
#    - customer name
#    - passes bought
#    - total tokens
#    - total cost
#    - games available
#ANSWER
Customer_name='Michelle'
Number_of_passes=12
tokens_per_pass=12
price_per_pass=20
tokens_required_per_game=4
#Calucaute
#total tokens
# total cost
# games available  (use 'floor division' to get a whole number)
total_tokens= Number_of_passes*tokens_per_pass
total_cost=Number_of_passes*price_per_pass
games_available= total_tokens //tokens_required_per_game

print("----- Purchase Summary -----")
print("Customer Name:",Customer_name)
print("Passes Bought:",Number_of_passes)
print("Total Tokens:",tokens_per_pass)
print("Total Cost:$",total_cost)
print("Games Available:", games_available)



