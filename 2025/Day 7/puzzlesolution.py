# Get grid
file_path = "puzzleinput.txt"
file_object = open(file_path, "r")

grid = []

for line in file_object:
    grid.append(list(line.strip()))

file_object.close()

print(grid)

visited = []
for i in range(len(grid)):
    row = []
    
    for j in range(len(grid[0])):
        row.append(False)
    
    visited.append(row)


# def recursive_tachyon(start_x, start_y):
#     current_x = start_x
#     current_y = start_y
#     splits = 0

#     while (True):
#         if (current_x < 0 or current_x >= len(grid[0]) or current_y < 0 or current_y >= len(grid)):
#             return splits
        
#         if (visited[current_y][current_x] == False):
#             visited[current_y][current_x] = True

#             if (grid[current_y][current_x] == "^"):
#                 return 1 + recursive_tachyon(current_x-1, current_y+1) + recursive_tachyon(current_x + 1, current_y+1)
#             else:
#                 current_y += 1
#         else:
#             return splits

def recursive_tachyon(start_x, start_y):
    print("f")


# Start at S
start_y = 0
start_x = 0

for i in range(len(grid[0])):
    if grid[0][i] == 'S':
        start_x = i
        break


print(start_x, start_y)

count = recursive_tachyon(start_x, start_y)
print(count)