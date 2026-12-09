# IRENE -> Task 1:  To do: Turn the csv into a 2D array
    # every row is an array of strings
    # we need to turn the strings into numbers
# From https://www.geeksforgeeks.org/pandas/reading-csv-files-in-python/
import pandas as pd
df = pd.read_csv("items.csv")
# print(df) # Prints whole table

items = df['Item'].values.tolist()
values = df['Happiness'].values.tolist()
weight = df['Price'].values.tolist()

# print(items)
# print(values)
# print(weight)



# BERNI: Task 2: implement knapsack on that to get the answer - save it and don't display yet


# CALEB, AZU: Task 3 (2 people): Handle user input - add price and compare to budget and stop once price is over budget
# if the user makes a mistake but still has options we keep going - they can add something eveif they
# are over budget but they we tell them 
# if there are no more lower options we stop the loop
# keep track of the lowest prices to compare to what the user has left 

# we give them three chances to get it
# if they don't after the third time we show knapsack (maybe the table)