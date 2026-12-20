# Part 1
# # Open file
# file_path = "puzzleinput.txt"
# file_object = open(file_path, "r")


# grid = []

# width = 0
# height = 0

# # Get grid
# for line in file_object:
#     temp_list = []

#     for i in range(len(line.strip())):
#         temp_list.append(line[i])

#     grid.append(temp_list)
#     width = len(line.strip())

# height = len(grid)

# num_rolls = 0

# new_grid = []

# for y in range(height):
#     grid_row = []
    
#     for x in range(width):
#         current_rolls = 0

#         # Check top
#         if (grid[y][x] == "@"):
#             if (y-1 >= 0):
#                 # Check top left corner
#                 if (x-1 >= 0):
#                     if (grid[y-1][x-1] == "@"):
#                         current_rolls += 1

#                 # Check top
#                 if (grid[y-1][x] == "@"):
#                     current_rolls += 1

#                 # Check top right corner
#                 if (x+1 < width):
#                     if (grid[y-1][x+1] == "@"):
#                         current_rolls += 1

#             # Check bottom
#             if (y+1 < height):
#                 # Check bottom left corner
#                 if (x-1 >= 0):
#                     if (grid[y+1][x-1] == "@"):
#                         current_rolls += 1
#                 # Check bottom
#                 if (grid[y+1][x] == "@"):
#                     current_rolls += 1

#                 # Check bottom right corner
#                 if (x+1 < width):
#                     if (grid[y+1][x+1] == "@"):
#                         current_rolls += 1

#             # Check left
#             if (x-1 >= 0):
#                 if (grid[y][x-1] == "@"):
#                     current_rolls += 1

#             # Check right
#             if (x+1 < width):
#                 if (grid[y][x+1] == "@"):
#                     current_rolls += 1

#             if (current_rolls < 4):
#                 grid_row.append("X")
#                 num_rolls += 1
#             else:
#                 grid_row.append("@")

#         else:
#             grid_row.append(".")

#     new_grid.append(grid_row)

# print(new_grid)
# print(num_rolls)
# file_object.close()



# Part 2
# Open file
file_path = "puzzleinput.txt"
file_object = open(file_path, "r")


grid = []

width = 0
height = 0

# Get grid
for line in file_object:
    temp_list = []

    for i in range(len(line.strip())):
        temp_list.append(line[i])

    grid.append(temp_list)
    width = len(line.strip())

height = len(grid)

old_num_rolls = 0
new_num_rolls = 0
rolls_removed = 0

for y in range(height):
    for x in range(width):
        if grid[y][x] == "@":
            old_num_rolls += 1

while (True):
    new_grid = []
    new_num_rolls = 0

    for y in range(height):
        grid_row = []
        
        for x in range(width):
            current_rolls = 0

            # Check top
            if (grid[y][x] == "@"):
                if (y-1 >= 0):
                    # Check top left corner
                    if (x-1 >= 0):
                        if (grid[y-1][x-1] == "@"):
                            current_rolls += 1

                    # Check top
                    if (grid[y-1][x] == "@"):
                        current_rolls += 1

                    # Check top right corner
                    if (x+1 < width):
                        if (grid[y-1][x+1] == "@"):
                            current_rolls += 1

                # Check bottom
                if (y+1 < height):
                    # Check bottom left corner
                    if (x-1 >= 0):
                        if (grid[y+1][x-1] == "@"):
                            current_rolls += 1
                    # Check bottom
                    if (grid[y+1][x] == "@"):
                        current_rolls += 1

                    # Check bottom right corner
                    if (x+1 < width):
                        if (grid[y+1][x+1] == "@"):
                            current_rolls += 1

                # Check left
                if (x-1 >= 0):
                    if (grid[y][x-1] == "@"):
                        current_rolls += 1

                # Check right
                if (x+1 < width):
                    if (grid[y][x+1] == "@"):
                        current_rolls += 1

                if (current_rolls < 4):
                    grid_row.append(".")
                    rolls_removed += 1
                else:
                    grid_row.append("@")

            else:
                grid_row.append(".")

        new_grid.append(grid_row)

    
    grid = new_grid
    
    for y in range(height):
        for x in range(width):
            if (grid[y][x] == "@"):
                new_num_rolls += 1
    
    if (new_num_rolls == old_num_rolls):
        break

    old_num_rolls = new_num_rolls

    # print(new_grid)
    # print(new_num_rolls)

print(rolls_removed)
file_object.close()