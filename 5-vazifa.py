def anagrammi(soz1, soz2):
    s1 = soz1.replace(" ", "").lower()
    s2 = soz2.replace(" ", "").lower()
    return sorted(s1) == sorted(s2)

print(anagrammi("listen", "silent"))  # True
print(anagrammi("apple", "angel"))    # False
print(anagrammi("thing", "night"))    # True
