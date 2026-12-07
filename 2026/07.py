import re
import sys

def read_input(lines):
	n = '(?:[1-9][0-9]*|0)'
	p = '([A-Z]+)'
	p1 = f'(?:at ({n},{n}))'
	p2 = f'(?:([-+]{n},[-+]{n}) from {p})'
	p3 = f'(?:between {p} and {p})'
	pattern = re.compile(f'^{p} is (?:{p1}|{p2}|{p3})$')

	locs = {}
	for line_num, line in enumerate(lines, start=1):
		m = pattern.match(line)
		if not m:
			return f'Line {line_num} doesn\'t match pattern!'
		loc1, pos1, pos2, loc2, loc3, loc4 = m.groups()
		if pos1:
			x,y = pos1.split(',')
			locs[loc1] = int(x),int(y)
		elif pos2:
			x,y = pos2.split(',')
			locs[loc1] = (int(x),int(y)),loc2
		else:
			locs[loc1] = loc3,loc4
	return locs

def solve(locs, want):
	used = set()
	todo = {want}
	while todo:
		used |= todo
		todo = {b for a in todo for b in locs[a] if isinstance(b, str)} - used
	todo = set()
	done = set()
	for loc in used:
		a,b = locs[loc]
		if isinstance(b, str):
			todo.add(loc)
		else:
			done.add(loc)
	while todo:
		new_done = set()
		for loc in todo:
			a,b = locs[loc]
			if b not in done: continue
			if not isinstance(a, str):
				dx,dy = a
				x,y = locs[b]
				locs[loc] = x+dx,y+dy
				new_done.add(loc)
			elif a in done:
				x1,y1 = locs[a]
				x2,y2 = locs[b]
				locs[loc] = (x1+x2)//2,(y1+y2)//2
				new_done.add(loc)
		done |= new_done
		todo -= new_done
	x,y = locs[want]
	return f'{x},{y}'

def main(lines):
	locs = read_input(lines)
	print('Part 1:', solve(locs, 'SHOVEL'))

sys.exit(main(sys.stdin))
