file_path = "puzzleinput.txt"
file_object = open(file_path, "r")
line = file_object.readline().strip()
file_object.close()

sequence = "roygbv"
current_position = 0
total_dist_travelled = 0

for cmd in line:
    if ((sequence.index(cmd) % len(sequence)) <= current_position):
        total_dist_travelled += sequence.index(cmd) + len(sequence) - (current_position)
    else:
        total_dist_travelled += sequence.index(cmd) - (current_position)

    current_position = sequence.index(cmd)

print(total_dist_travelled)


# Part 2
available_colors = dict()

for cmd in line:
    if (cmd not in available_colors):
        available_colors[cmd] = 1
    else:
        available_colors[cmd] += 1

sequence = "roygbv"
max_dist_travelled = 0
current_position = 0

while available_colors:
    # Choose next color
    index = 0
    for index in range(current_position, current_position - len(sequence), -1):
        if sequence[index] in available_colors and available_colors[sequence[(len(sequence) + index) % len(sequence)]] > 0:
            max_dist_travelled += len(sequence) + index - current_position
            current_position = (len(sequence) + index) % len(sequence)
            break

    # Delete next color
    if sequence[index] in available_colors:
        available_colors[sequence[index]] -= 1
        if (available_colors[sequence[index]] == 0):
            available_colors.pop(sequence[index])

print(max_dist_travelled)