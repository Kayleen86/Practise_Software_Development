
# Input 
example_input = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
];


# Function
def idw(grid):

    # Create a new grid as said in the instructions
    new_grid = []
    for row in grid:
        new_grid.append(row.copy())

    p = 2 # The power parameter

    # Find the missing values and their position
    for i, row in enumerate(grid):
        for j, element in enumerate(row):
            if element is None:

                sum_values = 0
                sum_weights = 0

                # Find the known values
                for k, row2 in enumerate(grid):
                    for l, value in enumerate(row2):
                        if value is not None:

                            # Calculate the Euclidean distance
                            d = ((i-k)**2 + (j-l)**2)**0.5

                            # Calculate the weight
                            w = 1 / d**p

                            # Sum of weighted values and weights
                            sum_values += w * value
                            sum_weights += w

                print(sum_values, sum_weights)

    return new_grid

# Calling the function
result = idw(example_input)