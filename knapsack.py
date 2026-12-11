import pandas as pd
import random
df = pd.read_csv("items.csv")

items = df['Item'].values.tolist()
values = df['Happiness'].values.tolist()
weight = df['Price'].values.tolist()

# Knapsack implementation
def knapsack(values, weight, C):
	n = len(values)
	A = [[0 for _ in range(C + 1)] for _ in range(n + 1)]

	for c in range (C + 1):
		A[0][c] = 0  
	for i in range (1, n+1): 
		for c in range (C+1): 
			if weight[i-1] > c: 
				A[i][c] = A[i-1][c]
			else: 
				A[i][c] = max(A[i-1][c], A[i-1][c-weight[i-1]]+values[i-1])
	return A[n][C] 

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
            print("\nYou could have gotten " + str(maxHappiness) + " happiness")
            tryAgain = False