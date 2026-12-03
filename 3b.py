def tuple_subtract(tuple1: tuple, tuple2:tuple) -> tuple:
    return (tuple1[0] - tuple2[0], tuple1[1] - tuple2[1])

def tuple_add(tuple1: tuple, tuple2:tuple) -> tuple:
    return (tuple1[0] + tuple2[0], tuple1[1] + tuple2[1])

raw_data = ""
trees = []
trees_by_y = {}
trees_by_x = {}

with open("in.txt") as input_file:
    raw_data = input_file.read()

raw_data = raw_data.split("\n")[:-1]

for y in range(len(raw_data)):
    for x in range(len(raw_data[y])):
        if raw_data[y][x] == '#':

            trees.append((y,x))

trees_set = set(trees)

squares = 0

#Loop to find the squares
for t1_idx in range(len(trees)-1):
    for t2_idx in range(t1_idx+1, len(trees)):
        t1 = trees[t1_idx]
        t2 = trees[t2_idx]

        line = tuple_subtract(t1, t2)
        line_perp = (line[1], -line[0])

        t3 = tuple_subtract(t1, line_perp)
        t4 = tuple_subtract(t2, line_perp)
        if t3 in trees_set and t4 in trees_set:
            squares += 1

print(squares/2)
