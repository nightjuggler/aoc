import sys

def print_grid(done, size):
	for y in range(size):
		print(''.join([done.get((x,y), '.') for x in range(size)]))

def get_time(done):
	times = dict(zip('#|-F7LJ', (0,2,3,5,7,11,13)))
	return sum(times[tile]*(1+y+x*1000) for (x,y),tile in done.items())

def get_done_and_todo(rows):
	rows = [row.strip() for row in rows]
	size = len(rows)
	assert all(len(row) == size for row in rows)
	assert all(row.strip('.#|-F7LJ') == '' for row in rows)

	done = {}
	todo = set()
	for y, row in enumerate(rows):
		for x, tile in enumerate(row):
			if tile == '.':
				todo.add((x,y))
			else:
				done[x,y] = tile
	return done, todo, size

def part1(done, todo):
	combos = (0,1),(0,2),(0,3),(1,2),(1,3),(2,3)
	conns2tile = dict(zip(combos, 'J-7L|F'))
	obsts2tile = dict(zip(combos, 'F|L7-J'))
	check = todo
	while check:
		new_done = set()
		for x,y in check:
			conns = []
			obsts = []
			for side,conn,axy in (
				(0, '-FL', (x-1,y)),
				(1, '|F7', (x,y-1)),
				(2, '-7J', (x+1,y)),
				(3, '|LJ', (x,y+1)),
			):
				if tile := done.get(axy):
					(conns if tile in conn else obsts).append(side)
				elif axy not in todo:
					obsts.append(side)
			if len(conns) == 2:
				done[x,y] = conns2tile[tuple(conns)]
				new_done.add((x,y))
			elif len(obsts) == 2:
				done[x,y] = obsts2tile[tuple(obsts)]
				new_done.add((x,y))
		todo -= new_done
		check = {axy for x,y in new_done
			for axy in ((x-1,y),(x,y-1),(x+1,y),(x,y+1)) if axy in todo}
	return get_time(done)

def part2(done, todo):
	pass

def main(rows):
	done, todo, size = get_done_and_todo(rows)
	print('Part 1:', part1(done, todo))
	print('Part 2:', part2(done, todo))
main(sys.stdin)
