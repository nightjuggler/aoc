from collections import Counter
import sys

def main(programs):
	c2i = {c: i for i, c in enumerate('roygbv')}
	for line in programs:
		program = [c2i[c] for c in line.strip()]
		color = distance = 0
		for next_color in program:
			distance += next_color - color + (0 if next_color > color else 6)
			color = next_color
		print('Part 1:', distance)
		program = Counter(program)
		color = 0
		distance = 6*program[0]
		for next_color in range(5, 0, -1):
			if n := program[next_color]:
				distance += next_color - color + 6*(n - (next_color > color))
				color = next_color
		print('Part 2:', distance)
main(sys.stdin)
