""" Part 1
# Open file
file_path = "puzzleinput.txt"
file_object = open(file_path, "r")

sum = 0

for line in file_object:
    line_str = line.strip()

    largest = 0

    for i in range(len(line_str)-1):
        for j in range(i+1, len(line_str)):
            num = int(line_str[i] + line_str[j])

            if (num > largest):
                largest = num
    
    sum += largest


print(sum)
file_object.close()
"""



# Open file
file_path = "puzzleinput.txt"
file_object = open(file_path, "r")

sum = 0

for line in file_object:
    line_str = line.strip()

    largest = 0

    for i in range(len(line_str)-(12+1)):
        temp_str = line_str[i]

        for k in range(1, 12+1):
            for j in range(i+k, len(line_str)-(12-k)):
                temp_str = temp_str + line_str[j]

        if (int(temp_str) > largest):
            largest = int(temp_str)
    
    sum += largest


print(sum)
file_object.close()