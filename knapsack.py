# IRENE -> Task 1:  To do: Turn the csv into a 2D array
    # every row is an array of strings
    # we need to turn the strings into numbers
# From https://www.geeksforgeeks.org/pandas/reading-csv-files-in-python/
import pandas as pd
import random
df = pd.read_csv("items.csv")
# print(df) # Prints whole table

items = df['Item'].values.tolist()
values = df['Happiness'].values.tolist()
weight = df['Price'].values.tolist()

# print(items)
# print(values)
# print(weight)

# BERNI: Task 2: implement knapsack on that to get the answer - save it and don't display yet

def knapsack(values, weight, C):
	n = len(values)
	A = [[0 for _ in range(C + 1)] for _ in range(n + 1)] # I forgot how to declare a 2D array in python
	# so I got this structure from: 
    # https://medium.com/@ryan_forrester_/how-to-make-a-matrix-in-python-a-detailed-guide-521c9a7d139e

	for c in range (C + 1):
		A[0][c] = 0  
	for i in range (1, n+1): 
		for c in range (C+1): 
			if weight[i-1] > c: 
				A[i][c] = A[i-1][c]
			else: 
				A[i][c] = max(A[i-1][c], A[i-1][c-weight[i-1]]+values[i-1])
	return A[n][C] 


# print(knapsack([60, 100, 120], [10, 20, 30], 50)) #should be 220
# print(knapsack([60, 300, 120], [10, 20, 30], 20)) #should be 300


# CALEB, AZU: Task 3 (2 people): Handle user input - add price and compare to budget and stop once price is over budget
# if the user makes a mistake but still has options we keep going - they can add something eveif they
# are over budget but they we tell them 
# if there are no more lower options we stop the loop
# keep track of the lowest prices to compare to what the user has left 

# we give them three chances to get it
# if they don't after the third time we show knapsack (maybe the table)

# Create subset of the items
numItems = 5
for i in range(len(items) - numItems):
    j = random.randint(0, len(items)-1)
    items.pop(j)
    values.pop(j)
    weight.pop(j)

# Run knapsack
budget = 10
maxHappiness = knapsack(values, weight, budget)

# Loop until user gives up or gets it
tryAgain = True
count = 0
while tryAgain:
    # Copy variables to local instances to the loop
    localBudget = budget
    localItems = items.copy()
    localValues = values.copy()
    localWeight = weight.copy()
    happiness = 0
    boughtItems = []

    # Game set up
    print("=" * 50)
    print("             THE HAPPINESS GAME")
    print("=" * 50)
    print("\nHello! You're Bob and you want to be happy!")
    print("You are at the store and can buy ONE OF EACH of the following items with a $" + str(budget) + " budget")
    print("-" * 50)

    
    # Repeat until to significant budget
    while (localWeight and localBudget >= min(localWeight)):
        print("\nYour remaining budget is $" + str(localBudget))
        print("-" * 50)
        for i in range(len(localItems)):
            print(str(i) + ": " + localItems[i] + " gives " + str(localValues[i]) + " happiness for $" + str(localWeight[i]))
        selection = ""

        # Handle invalid inputs
        try:
            selection = int(input("Make your selection: "))
        except ValueError:
            print("Invalid selection, try again")
            continue
        if selection < 0 or selection >= len(localItems):
              print("Invalid selection. try again")
              continue
        # Remove selection
        localBudget = localBudget - localWeight.pop(selection)
        happiness = happiness + localValues.pop(selection)
        boughtItems.append(localItems.pop(selection))

    # Report result
    print("-" * 55)
    print("\nYOUR SHOPPING CART")
    print("-" * 55)
    print("Items purchased:", ", ".join(boughtItems) if boughtItems else "None yet")
    print("Total happiness:", happiness)
    print("Remaining budget: $" + str(localBudget))
    print("-" * 55)
   
    count = count + 1
    if (happiness == maxHappiness):
        print("\nYou are happy as can be!")
        tryAgain = False
    elif count == 3:
        print("\nYou've tried too many times. You could have gotten " + str(maxHappiness) + " happiness")
        tryAgain = False
    else:
        repeat = input("\nYou could have done better. Try again? (Type no, otherwise it is yes)\n")
        if repeat == "no":
            tryAgain = False