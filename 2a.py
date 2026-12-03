def checkpoint_to_num(checkpoint) -> int:
    if checkpoint == 'r':
        return 0
    if checkpoint == 'o':
        return 1
    if checkpoint == 'y':
        return 2
    if checkpoint == 'g':
        return 3
    if checkpoint == 'b':
        return 4
    if checkpoint == 'v':
        return 5
    raise ValueError


raw_data = ""
data = []

with open("in.txt") as input_file:
    raw_data = input_file.read()

data = raw_data.split("\n")[0]

dist = 0
dist += checkpoint_to_num(data[0])

if dist == 0:
    dist = 6

for char_idx in range(len(data)-1):
    checkpoint = checkpoint_to_num(data[char_idx])
    next_checkpoint = checkpoint_to_num(data[char_idx+1])
    distance = next_checkpoint - checkpoint
    if distance <= 0:
        distance += 6
    print(distance)
    dist += distance

print(dist)
