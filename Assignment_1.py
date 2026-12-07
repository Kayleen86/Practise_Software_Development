
# Input 
example_input = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
];


#Function 
def idw(grid):

    # Create a new grid as said in the instructions
    new_grid = []
    for row in grid:
        new_grid.append(row.copy()) #row.copy() does create a copy fo the actual row of the original grid and new_grid.append() inserts this row to the new raster

   # Find the missing values and their position
    for i, row in enumerate(grid):
        for j, element in enumerate(row):
             if element is None:


                  #Find the known values
                  for k, row2 in enumerate(grid):
                        for l, value in enumerate(row2):
                             if value is not None:


                                  # Calculate the Euclidean distance
                                  d = ((i - k) ** 2 + (j - l) ** 2) ** 0.5
                                  print(d)
   
   
    return new_grid

# Calling the function
result = idw(example_input)