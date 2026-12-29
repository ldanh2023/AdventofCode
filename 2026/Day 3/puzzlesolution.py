file_path = "puzzleinput.txt"
file_object = open(file_path, "r")

grid = []
for line in file_object:
    line = list(line.strip())
    grid.append(line)

file_object.close()


num_squares = 0

for row in range(len(grid)):
    for column in range(len(grid[0])):
        if (grid[row][column] == "#"):
            for test_col in range(column + 1, len(grid[0])): # right corner edge will always be in same row
                if (grid[row][test_col] == "#"):
                    side_length = test_col - column

                    if (row + side_length < len(grid)):
                        if (grid[row + side_length][column] == "#" and grid[row + side_length][test_col] == "#"):
                            num_squares += 1

print(num_squares)


# Part 2
part2_num_squares = 0

for row in range(len(grid)):
    for column in range(len(grid[0])):
        if (grid[row][column] == "#"):
            for test_row in range(row, len(grid)):
                for test_col in range(column + 1, len(grid[0])): # right corner edge will always be in same row
                    if (grid[test_row][test_col] == "#"):
                        change_in_x = test_row - row
                        change_in_y = test_col - column

                        if (row + change_in_y < len(grid) and test_row + change_in_y < len(grid) and column - change_in_x >= 0 and test_col - change_in_x >= 0):
                            if (grid[row + change_in_y][column - change_in_x] == "#" and grid[test_row + change_in_y][test_col - change_in_x] == "#"):
                                part2_num_squares += 1

print(part2_num_squares)