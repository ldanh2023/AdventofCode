import heapq

file_path = "puzzleinput.txt"
file_object = open(file_path, "r")

count = dict()
non_repeat = set()

for line in file_object:
    line = line.strip()
    if not line:
        continue
    num = int(line)
    if (num not in count):
        count[num] = 1
    else:
        count[num] += 1

top_3 = heapq.nlargest(3, count.items(), key=lambda item: item[1])

print(top_3)
print(top_3[0][0] * top_3[1][0] * top_3[2][0])

# Part 2
print("Part 2 - Solution")

bottom_3 = heapq.nsmallest(3, count.items(), key=lambda item: item[1])

print(bottom_3)
print(bottom_3[0][0] * bottom_3[1][0] * bottom_3[2][0])

file_object.close()