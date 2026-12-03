raw_data = ""
data = []

with open("in.txt") as input_file:
    raw_data = input_file.read()

data = raw_data.split("\n")[:-1]
data = [int(n) for n in data]

dict = {}

for n in data:
    try:
        dict[n] = dict[n] + 1
    except:
        dict[n] = 1

arrays = [[k,v] for k,v in dict.items()]
arrays.sort(key=lambda k: k[1], reverse=False)
print(arrays[0][0]*arrays[1][0]*arrays[2][0])
