# Done in Python for practice
import math


# Read from file
file_path = "puzzleinput.txt"
file_object = open(file_path, "r")



# Part 1 - Solution
# current_index = 50
# count = 0

# # Gets line by line
# for line in file_object:
#     if (line.startswith(("L", "R"))):
#         length_of_line = len(line.rstrip('\n'))
#         tempsto = 0

#         # Line starts with "L"
#         if (line.startswith("L")):
#             for i in range(1, length_of_line):
#                 tempsto += int(line[i])*(10**(length_of_line - i - 1))

#             if (current_index - tempsto < 0):
#                 new_index = (100 - (tempsto - current_index))%100
#                 current_index = new_index
#             else:
#                 current_index = current_index - tempsto

#         # Line starts with "R"
#         else:
#             for i in range(1, length_of_line):
#                 tempsto += int(line[i])*(10**(length_of_line - i - 1))

#             if (current_index + tempsto > 99):
#                 new_index = (current_index + tempsto) % 100
#                 current_index = new_index
#             else:
#                 current_index = current_index + tempsto


#         if (current_index == 0):
#             count += 1

# file_object.close()

# print(f"Number of 0's: {count}")




# Part 2 - Solution
current_index = 50
count = 0

print(f"Index: {current_index}")

# Gets line by line
for line in file_object:
    if (line.startswith(("L", "R"))):
        length_of_line = len(line.rstrip('\n'))
        tempsto = 0

        # Line starts with "L"
        if (line.startswith("L")):
            for i in range(1, length_of_line):
                tempsto += int(line[i])*(10**(length_of_line - i - 1))

            if (current_index - tempsto < 0):
                new_index = (100 - (tempsto - current_index))%100

                # Count how many times, it passes through zero, don't count if it ends up at zero
                # count += abs(math.floor((current_index - tempsto) / (100)))
                # count += (tempsto - current_index) // 100 + 1
                # count += (current_index // 100) - ((current_index - tempsto) // 100)
                count += abs((current_index - tempsto) // 100 - current_index // 100)
                # if (new_index == 0):
                #     count -= 1
                
                current_index = new_index
            else:
                current_index = current_index - tempsto

        # Line starts with "R"
        else:
            for i in range(1, length_of_line):
                tempsto += int(line[i])*(10**(length_of_line - i - 1))

            if (current_index + tempsto > 99):
                new_index = (current_index + tempsto) % 100

                # Count how many times, it passes through zero, don't count if it ends up at zero
                # count += (current_index + tempsto) // 100
                # count += (tempsto - (100 - current_index)) // 100 + 1
                # count += ((current_index + tempsto) // 100) - (current_index // 100)
                count += abs((current_index + tempsto) // 100 - current_index // 100)
                if current_index == 0 and abs(tempsto) < 100:
                    count -= 1


                # if (new_index == 0):
                #     count -= 1
                
                current_index = new_index
            else:
                current_index = current_index + tempsto


        # If count ends up at zero, add 1
        # if (current_index == 0):
        #     count += 1

        print(f"Index: {current_index}, Count: {count}")


file_object.close()

print(f"Number of 0's: {count}")


# Works for R (right rotations), not for L rotations