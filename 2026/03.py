import sys

def part1(rows, sets):
	count = 0
	for y1 in range(len(rows)-1):
		row = rows[y1]
		rowlen = len(row)
		for i in range(rowlen-1):
			x1 = row[i]
			for j in range(i+1, rowlen):
				x2 = row[j]
				y2 = y1 + x2 - x1
				row2 = sets.get(y2)
				if row2 and x1 in row2 and x2 in row2:
					count += 1
	return count

def part2(rows, sets):
	def is_square(y1, x1, y2, x2):
		x3 = x2 - (y2-y1)
		y3 = y2 + (x2-x1)
		row3 = sets.get(y3)
		if not row3 or x3 not in row3: return False
		x4 = x3 - (x2-x1)
		y4 = y3 - (y2-y1)
		row4 = sets.get(y4)
		if not row4 or x4 not in row4: return False
		return True

	num_rows = len(rows)
	return sum(is_square(y1, x1, y2, x2)
		for y1 in range(num_rows-1)
		for x1 in rows[y1]
		for y2 in range(y1, num_rows)
		for x2 in rows[y2]
		if x2 > x1)

def main(rows):
	rows = [row.strip() for row in rows]
	size = len(rows)
	assert all(len(row) == size for row in rows)
	assert all(row.strip('#.') == '' for row in rows)
	rows = [[x for x, c in enumerate(row) if c == '#'] for row in rows]
	sets = {y: set(row) for y, row in enumerate(rows) if row}

	print('Part 1:', part1(rows, sets))
	print('Part 2:', part2(rows, sets))
main(sys.stdin)
