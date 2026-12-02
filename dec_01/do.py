
counts = dict()
with open('dec_01/input.txt', 'r') as f:
    for line in f:
        num = int(line.strip())
        
        if num not in counts:
            counts[num] = 0
        counts[num] += 1

big_keys = []
big_vals = []

small_keys = []
small_vals = []

# Two assumptions: 
# 1. at least three items in the list
# 2. no ties for the third most-likely item

for count in counts:

    if len(big_keys) < 3:
        big_keys.append(count)
        big_vals.append(counts[count])
        small_keys.append(count)
        small_vals.append(counts[count])

    if counts[count] > min(big_vals): 
        swap_index = big_vals.index(min(big_vals))
        big_keys[swap_index] = count
        big_vals[swap_index] = counts[count]

    if counts[count] < max(small_vals):
        swap_index = small_vals.index(max(small_vals))
        small_keys[swap_index] = count
        small_vals[swap_index] = counts[count]

print("TOP 3...")
print(big_keys, big_vals)
print(big_keys[0]*big_keys[1]*big_keys[2])

print("BOTTOM 3...")
print(small_keys, small_vals)
print(small_keys[0]*small_keys[1]*small_keys[2])
