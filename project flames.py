name1 = input("Enter first name: ").lower().replace(" ", "")
name2 = input("Enter second name: ").lower().replace(" ", "")

a = list(name1)
b = list(name2)


for ch in a.copy():
    if ch in b:
        a.remove(ch)
        b.remove(ch)

n = len(a + b)

if n > 0:
    s = "flames"

    while len(s) != 1:
        i = n % len(s) - 1
        if i == -1:
            s = s[:-1]
        else:
            s = s[i+1:] + s[:i]

    result = {
        "f": "Friends",
        "l": "Love",
        "a": "Affection",
        "m": "Marriage",
        "e": "enemies",
        "s": "Siblings"
    }

    print("Result:", result[s])
else:
    print("Please enter valid names.")

