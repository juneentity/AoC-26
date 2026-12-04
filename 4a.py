raw_data = ""

with open("in.txt") as input_file:
    raw_data = input_file.read()

raw_data = raw_data.split("\n")[:-1]

instructions = 0

for barcode in raw_data:
    legible_colors = {}
    for i in range(len(barcode)):
        if barcode[i] != "?":
            try:
                legible_colors[barcode[i]].append(i)
            except:
                legible_colors[barcode[i]] = [i]
    current_instructions = 1
    if len(legible_colors) > 0:
        for i in range(1, len(barcode)+1):
            too_small_flag = False
            occupied_slots = {}
            for color, positions in legible_colors.items():
                slots = list({p%i for p in positions})
                for slot in slots:
                    if slot not in occupied_slots: # It's an empty slot
                        occupied_slots[slot] = color
                    elif slot in occupied_slots and occupied_slots[slot] != color: #It's not an empty slot, and it's occupied by a diff color
                        too_small_flag = True
                        break
                if too_small_flag:
                    break
            if not too_small_flag:
                current_instructions = i
                break
    print(current_instructions)
    instructions += current_instructions
print(instructions)
