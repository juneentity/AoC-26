raw_data = ""
trees_by_y = {}
trees_by_x = {}
#d stands for diagonal, x-y. a point 2,10 would have d=-8. 0 is the primary diagonal through 0,0.
trees_by_d = {}

with open("in.txt") as input_file:
    raw_data = input_file.read()

raw_data = raw_data.split("\n")[:-1]

for y in range(len(raw_data)):
    for x in range(len(raw_data[y])):
        if raw_data[y][x] == '#':

            try:
                trees_by_x[x].append(y)
            except:
                trees_by_x[x] = [y]

            try:
                trees_by_y[y].append(x)
            except:
                trees_by_y[y] = [x]

            try:
                trees_by_d[x-y].append(x)
            except:
                trees_by_d[x-y] = [x]

squares = 0

#Loop to find the squares
for y1 in trees_by_y:
    for x1 in trees_by_y[y1]:
        #^ Confirmed the tree on the top left
        d = x1-y1
        tree_index_in_d = trees_by_d[d].index(x1)
        if tree_index_in_d < len(trees_by_d[d])-1:
            for x2 in trees_by_d[d][tree_index_in_d+1:]:
                ##^ Confirmed the tree on the bottom right
                y2 = x2-d
                if y2 in trees_by_x[x1] and x2 in trees_by_y[y1]:
                    #^ Confirmed trees on bottom left and top right
                    squares +=1

print(squares)
