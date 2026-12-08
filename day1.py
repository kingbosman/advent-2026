results = {}
with open("./resources/day1/input.txt", "r") as file:
    for line in file:
        number = line.replace("\n", "")
        if number in results:
            results[number] += 1
        else:
            results[number] = 1

# reversed = True  # part one
reversed = False  # part two

sorted = dict(sorted(results.items(), key=lambda item: item[1], reverse=reversed)[:3])
keys = list(sorted.keys())
print(int(keys[0]) * int(keys[1]) * int(keys[2]))
