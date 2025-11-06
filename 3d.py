arr = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
for x in arr:
    for y in x:
        for z in y:
            print(z, end=" ")
        print()
