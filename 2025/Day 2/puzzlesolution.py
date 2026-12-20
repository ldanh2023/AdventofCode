# Done in Python for practice


# Read from file
file_path = "puzzleinput.txt"
file_object = open(file_path, "r")


sum_invalid = 0

line = file_object.readline().strip()
# print(line)
list_numbers = line.split(',')
range_of_numbers_list = []

for i in list_numbers:
    temp_list = i.split('-')
    range_of_numbers_list.append(temp_list)

for i in range_of_numbers_list:
    for j in range(int(i[0]), int(i[1])+1):
        tmp_string = str(j)
        flag = False

        # Part 1
        # flag = True

        # Not palindrome checker, oops
        # for k in range(len(tmp_string)//2):
        #     if (tmp_string[k] != tmp_string[-(k+1)]):
        #         flag = False
        #         break

        """ First half problem
        # If not even, can't be split in half then automatically wrong
        if (len(tmp_string)%2 != 0):
            flag = False
        
        # Checking if first half is equal to second half
        for k in range(len(tmp_string)//2):
            if (tmp_string[k] != tmp_string[len(tmp_string)//2 + k]):
                flag = False
                break

        if (flag):
            sum_invalid += j
        """

        # Second half problem

        """ Broken code
        # num is number to be divided by
        for num in range(2, len(tmp_string)):
            # Only check if it can be evenly split
            if (len(tmp_string)%num == 0):
                count = 0

                for l in range(1, num):
                    for k in range(len(tmp_string)//num):
                        current_num = tmp_string[k]
                        # print(current_num)

                        # Check each section if they equal each other
                        if (current_num == tmp_string[len(tmp_string)//num * l + k]):
                            count += 1
                
                if (count == len(tmp_string)//num):
                    flag = True
                    break
        """
        # num is number to be divided by
        for num in range(2, len(tmp_string)+1):
            # Only check if it can be evenly split
            if (len(tmp_string)%num == 0):
                segment_length = len(tmp_string) // num
                count = 0

                for l in range(1, num):
                    for k in range(segment_length):
                        current_num = tmp_string[k]

                        # Check each section if they equal each other
                        if (current_num == tmp_string[segment_length * l + k]):
                            count += 1
                
                if (count == segment_length*(num-1)):
                    """
                    If:
                        - The number is split into num identical segments
                        - Each segment has segment_length characters

                    Then:
                        - Section 0 compares to section 1 --> segment_length characters
                        - Section 0 compares to section 2 --> segment_length characters
                        - Section 0 compares to section (num-1) --> segment_length characters
                    """
                    flag = True
                    break
                
        if (flag):
            sum_invalid += j

file_object.close()

print(f"Invalid sum: {sum_invalid}")