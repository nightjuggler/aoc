from collections import defaultdict
import re
import sys

def op2(x1,x2):
	return (x1+x2)//2
def op3(x1,x2):
	return 2*x1-x2

def add_offsets(locs):
	qual = {}
	for loc,instr in locs.items():
		t1 = [(b,c) for a,b,c in instr if a == 1]
		t3 = [c for a,b,c in instr if a == 3]
		if t1 and t3:
			qual[loc] = t1,t3
	todo = set()
	for a,(at1,at3) in qual.items():
		for x,b in at3:
			if not b in qual: continue
			bt1,bt3 = qual[b]
			for adxy,(ac,) in at1:
				for bdxy,(bc,) in bt1:
					if not (ac in qual and bc in qual): continue
					act1,act3 = qual[ac]
					for y,acb in act3:
						if acb == bc:
							adx,ady = adxy
							bdx,bdy = bdxy
							dx = (adx+bdx)//2
							dy = (ady+bdy)//2
							todo.add((x,y,(dx,dy)))
							todo.add((y,x,(-dx,-dy)))
	for a,b,dxdy in todo:
		locs[a].append((1,dxdy,(b,)))

def add_equals(locs):
	todo = set()
	def todo_add(a,b):
		assert a != b
		todo.add((a,b))
		todo.add((b,a))
	for loc,instr in locs.items():
		between = [c for a,b,c in instr if a == 2]
		n = len(between)
		if n > 1:
			for i in range(n-1):
				a,b = between[i]
				for j in range(i+1, n):
					c,d = between[j]
					if   a == c: todo_add(b,d)
					elif a == d: todo_add(b,c)
					elif b == c: todo_add(a,d)
					elif b == d: todo_add(a,c)
		between = [c for a,b,c in instr if a == 3]
		n = len(between)
		if n > 1:
			for i in range(n-1):
				a,b = between[i]
				for j in range(i+1, n):
					c,d = between[j]
					if b == d: todo_add(a,c)
	for a,b in todo:
		locs[a].append((2,op2,(b,b)))

def read_input(lines):
	n = '(?:[1-9][0-9]*|0)'
	p = '([A-Z]+)'
	p1 = f'(?:at ({n},{n}))'
	p2 = f'(?:([-+]{n},[-+]{n}) from {p})'
	p3 = f'(?:between {p} and {p})'
	pattern = re.compile(f'^{p} is (?:{p1}|{p2}|{p3})$')

	locs = defaultdict(list)
	for line_num, line in enumerate(lines, start=1):
		m = pattern.match(line)
		if not m:
			return f'Line {line_num} doesn\'t match pattern!'
		loc1, pos1, pos2, loc2, loc3, loc4 = m.groups()
		if pos1:
			x,y = pos1.split(',')
			locs[loc1].append((0,int(x),int(y)))
		elif pos2:
			x,y = pos2.split(',')
			x,y = int(x),int(y)
			locs[loc1].append((1,(x,y),(loc2,)))
			locs[loc2].append((1,(-x,-y),(loc1,)))
		else:
			locs[loc1].append((2,op2,(loc3,loc4)))
			locs[loc3].append((3,op3,(loc1,loc4)))
			locs[loc4].append((3,op3,(loc1,loc3)))
	return locs

def get_done_and_todo(locs, want):
	done = {}
	todo = set()
	check = {want}
	while check:
		new_check = set()
		for loc in check:
			if loc in done: continue
			xy = None
			deps = set()
			for a,b,c in locs[loc]:
				if a:
					deps.update(c)
				else:
					assert not xy
					xy = b,c
			if xy:
				done[loc] = xy
			else:
				todo.add(loc)
				new_check |= deps
		check = new_check - todo
	return done, todo

def solve(locs, want):
	done, todo = get_done_and_todo(locs, want)
	while todo:
		new_done = set()
		for loc in todo:
			for a,b,c in locs[loc]:
				if not all(p in done for p in c): continue
				assert loc not in done
				if a == 1:
					dx,dy = b
					x,y = done[c[0]]
					done[loc] = x+dx,y+dy
				else:
					xs,ys = zip(*(done[p] for p in c))
					done[loc] = b(*xs),b(*ys)
				new_done.add(loc)
				break
		todo -= new_done
		if not new_done: break
	if want in done:
		x,y = done[want]
		return f'{x},{y}'
	return None

def main(lines):
	locs = read_input(lines)
	add_offsets(locs)
	add_equals(locs)
	print('Part 1:', solve(locs, 'SHOVEL'))
	print('Part 1:', solve(locs, 'X'))

sys.exit(main(sys.stdin))
