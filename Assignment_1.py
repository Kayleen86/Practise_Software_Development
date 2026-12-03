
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


    return new_grid