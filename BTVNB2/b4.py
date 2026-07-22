n = int(input())

beer = n // 28
total = beer
shell = beer

while shell >= 3:
    new_beer = shell // 3
    total += new_beer
    shell = shell % 3 + new_beer

print(total)