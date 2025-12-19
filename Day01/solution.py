filename = "Day01/sequence.txt"

zero_count = 0
position = 50

with open(filename, 'r') as sequence:
    for line in sequence:
        direction = line[:1]
        count = int(line[1:])
        
        if direction == 'L':
            position -= count
        else:
            position += count

        if (position % 100) == 0:
            zero_count += 1

print(zero_count)
