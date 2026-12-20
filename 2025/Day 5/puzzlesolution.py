import sys

# Open file
file_path = "puzzleinput.txt"
file_object = open(file_path, "r")

list_of_ranges = []
list_of_numbers = []


for line in file_object:
    if ("-" in line):
        curr = line.strip()
        list_of_ranges.append(curr.split("-"))

    # If line not blank line
    elif (line != '\n'):
        list_of_numbers.append(int(line.strip()))

# print(list_of_ranges)
# print(list_of_numbers)

count = 0

# Iterate over numbers
for i in range(len(list_of_numbers)):
    for j in range(len(list_of_ranges)):
        if (list_of_numbers[i] >= int(list_of_ranges[j][0]) and list_of_numbers[i] <= int(list_of_ranges[j][1])):
            count += 1
            # print(list_of_numbers[i])
            break

print(f"Part 1: {count}")



# Part 2 - Works but is highly inefficient
# fresh_set = set()

# for i in range(len(list_of_ranges)):
#     for j in range(int(list_of_ranges[i][0]), int(list_of_ranges[i][1]) + 1):
#         fresh_set.add(j)

# print(len(fresh_set))

# file_object.close()


# Part 2 - More efficient
list_of_overlaps = []
list_of_overlaps.append([int(list_of_ranges[0][0]), int(list_of_ranges[0][1])])

for i in range(len(list_of_ranges)):
    str_case = ""
    curr_index = -1
    num_passes = 0

    # If bottom or top is in range already in list_of_overlaps, extend range
    for j in range(len(list_of_overlaps)):
        # Case 1: Both ends are extended
        if (int(list_of_ranges[i][0]) < list_of_overlaps[j][0] and int(list_of_ranges[i][1]) > list_of_overlaps[j][1]):
            curr_index = j
            str_case = "CASE1"
            break

        # Case 2: Lower end is in range, high end is extended
        elif (int(list_of_ranges[i][0]) >= list_of_overlaps[j][0] and int(list_of_ranges[i][0]) <= list_of_overlaps[j][1] and int(list_of_ranges[i][1]) > list_of_overlaps[j][1]):
            curr_index = j
            str_case = "CASE2"
            break

        # Case 3: High end is in range, low end is extended
        elif (int(list_of_ranges[i][0]) < list_of_overlaps[j][0] and int(list_of_ranges[i][1]) >= list_of_overlaps[j][0] and int(list_of_ranges[i][1]) <= list_of_overlaps[j][1]):
            curr_index = j
            str_case = "CASE3"
            break
        
        # Case 4: Same bounds
        elif (int(list_of_ranges[i][0]) == list_of_overlaps[j][0] and int(list_of_ranges[i][1]) == list_of_overlaps[j][1]):
            str_case = "CASE4"
            break
        else:
            # Else, add as new range (non-overlapping range)
            num_passes += 1
            
    
    if (str_case == "CASE1"):
        list_of_overlaps[curr_index][0] = int(list_of_ranges[i][0])
        list_of_overlaps[curr_index][1] = int(list_of_ranges[i][1])
    elif (str_case == "CASE2"):
        list_of_overlaps[curr_index][1] = int(list_of_ranges[i][1])
    elif (str_case == "CASE3"):
        list_of_overlaps[curr_index][0] = int(list_of_ranges[i][0])
    elif (num_passes == len(list_of_overlaps)):
        list_of_overlaps.append([int(list_of_ranges[i][0]), int(list_of_ranges[i][1])])

# There may still be overlapping ranges that are not combined
# print(list_of_overlaps)



# Sort by starting number, makes it easier to compare intervals
for i in range(len(list_of_overlaps)):
    min_num = list_of_overlaps[i]
    index = i

    for j in range(i, len(list_of_overlaps)):
        if (list_of_overlaps[j][0] < min_num[0]):
            min_num = list_of_overlaps[j]
            index = j

    list_of_overlaps[index] = list_of_overlaps[i]
    list_of_overlaps[i] = min_num

# print(list_of_overlaps)


# Combine if overlap
new_list = []
current = list_of_overlaps[0]

for i in range(1, len(list_of_overlaps)):
    # current[0] <= list_of_overlaps[i][0] is an invariant (already sorted list)

    # If current low is lower, but high is between next interval, extends interval
    if (current[1] >= list_of_overlaps[i][0] and current[1] <= list_of_overlaps[i][1]):
        current[1] = list_of_overlaps[i][1]
    # If current high is higher than next high
    elif (current[1] >= list_of_overlaps[i][1]):
        continue
    # If current high is lower than next low, new interval
    elif (current[1] <= list_of_overlaps[i][0]):
        new_list.append(current)
        current = list_of_overlaps[i]

# Add last interval to list
new_list.append(current)

# print(new_list)


#Add the range up
fresh_num = 0
for i in range(len(new_list)):
    fresh_num += new_list[i][1] - new_list[i][0] + 1

print(f"Part 2: {fresh_num}")