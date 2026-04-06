numbers = [int(x) for x in input().split()]
# print all numbers without spaces
# Mit sep="" alle Zahlen direkt hintereinander ausgeben
print(*numbers, sep="")