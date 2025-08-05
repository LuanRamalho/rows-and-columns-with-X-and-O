ROWS = 12
COLS = 12

for i in range(ROWS):
	for j in range(COLS):
		if (i + j) % 2 == 0:
			print("X", end=" ")
		else:
			print("O", end=" ")
	print()

input()