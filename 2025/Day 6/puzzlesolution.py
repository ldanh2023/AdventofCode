file_path = "puzzleinput.txt"
file_object = open(file_path, "r")

numbers_list = []
operations_list = []

for line in file_object:
    curr_line = line.strip().split()
    
    # print(curr_line)

    if (curr_line[0] == "+" or curr_line[0] == "*"):
        for i in curr_line:
            operations_list.append(i)
    else:
        numbers_list.append(curr_line)


# print(numbers_list)
# print(operations_list)

count = 0

for i in range(len(operations_list)):
    column_count = int(numbers_list[0][i])

    for j in range(1, len(numbers_list)):
        # print(f"Current number: {numbers_list[j][i]}")
        if operations_list[i] == "*":
            column_count *= int(numbers_list[j][i])
        else:
            column_count += int(numbers_list[j][i])
    
    # print(f"Column count: {column_count}")
    
    count += column_count

print(f"Count: {count}")

file_object.close()