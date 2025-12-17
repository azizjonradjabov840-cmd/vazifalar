set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}

natija = sorted(set1 ^ set2, reverse=True)

print(*natija)
