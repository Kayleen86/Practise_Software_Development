
import math 

# Input 
example_input = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
];


# Function
def idw(grid):

    # Create a new grid as said in the instructions
    result_grid = []
    for row in grid:
        result_grid.append(row.copy())

    p = 2 # The power parameter

    # Find the missing values and their position (https://realpython.com/ref/keywords/none/)
    for i, row in enumerate(grid):
        for j, element in enumerate(row):
            if element is None:

                sum_values = 0
                sum_weights = 0

                # Find the known values
                for k, known_row in enumerate(grid):
                    for l, value in enumerate(known_row):
                        if value is not None:

                            # Calculate the Euclidean distance
                            distance = math.sqrt((i-k)**2 + (j-l)**2)

                            # Calculate the weight
                            weight = 1 / distance**p

                            # Sum of weighted values and weights
                            sum_values += weight * value
                            sum_weights += weight

                # Calculate the IDW value
                result_grid[i][j] = sum_values / sum_weights

    return result_grid

# Calling the function
result = idw(example_input)

# Printing the result
#print(result)


# Better look
for row in result:
    print(row)