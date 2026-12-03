def tuple_subtract(tuple1: tuple, tuple2:tuple) -> tuple:
    return (tuple1[0] - tuple2[0], tuple1[1] - tuple2[1])

def tuple_add(tuple1: tuple, tuple2:tuple) -> tuple:
    return (tuple1[0] + tuple2[0], tuple1[1] + tuple2[1])

def in_bounds(bounds:tuple, point:tuple) -> tuple:
    return ((point[0] >= 0 and point[0]<=bounds[0]) and (point[1]>= 0 and point[1]<= bounds[1]))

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

            try:
                trees_by_x[x].append(y)
            except:
                trees_by_x[x] = [y]

            try:
                trees_by_y[y].append(x)
            except:
                trees_by_y[y] = [x]

squares = 0
bounds = (len(raw_data), len(raw_data[0]))

print(len(trees))

#Loop to find the squares
for t1_idx in range(len(trees)-1):
    for t2_idx in range(t1_idx+1, len(trees)):
        t1 = trees[t1_idx]
        t2 = trees[t2_idx]

        line = tuple_subtract(t1, t2)
        line_perp = (line[1], -line[0])

        t3 = tuple_subtract(t1, line_perp)
        t4 = tuple_subtract(t2, line_perp)
        if in_bounds(bounds, t3) and in_bounds(bounds, t4) and t3 in trees and t4 in trees:
            squares += 1

print(squares/2)
