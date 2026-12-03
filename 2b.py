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

def num_to_checkpoint(num) -> str:
    if num == 0:
        return 'r'
    if num == 1:
        return 'o'
    if num == 2:
        return 'y'
    if num == 3:
        return 'g'
    if num == 4:
        return 'b'
    if num == 5:
        return 'v'
    raise ValueError

raw_data = ""
data = []

with open("in.txt") as input_file:
    raw_data = input_file.read()

data = raw_data.split("\n")[0]

dict = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0
}

offset = 6
dist = 0

for char in data:
    dict[char] = dict[char] + 1

for checkpoint in dict:
    if dict[checkpoint] <= 0:
        offset -= 1
    else:
        dist += offset
        dist += (dict[checkpoint] - 1)*6
        offset = 5

print(dist)
