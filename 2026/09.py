import sys

def main(rows):
	rows = [row.strip() for row in rows]
	size = len(rows)
	assert all(len(row) == size for row in rows)
	assert all(row.strip('#.|-F7LJ') == '' for row in rows)

	done = {}
	todo = set()
	for y, row in enumerate(rows):
		for x, tile in enumerate(row):
			if tile == '.':
				todo.add((x,y))
			else:
				done[x,y] = tile
	conns2tile = {
		(0,1): 'J',
		(0,2): '-',
		(0,3): '7',
		(1,2): 'L',
		(1,3): '|',
		(2,3): 'F',
	}
	obsts2tile = {
		(0,1): 'F',
		(0,2): '|',
		(0,3): 'L',
		(1,2): '7',
		(1,3): '-',
		(2,3): 'J',
	}
	while todo:
		new_done = set()
		for x,y in todo:
			conns = []
			obsts = []
			for side,conn,axy in (
				(0,'-FL',(x-1,y)),
				(1,'|F7',(x,y-1)),
				(2,'-7J',(x+1,y)),
				(3,'|LJ',(x,y+1)),
			):
				if tile := done.get(axy):
					(conns if tile in conn else obsts).append(side)
				elif axy not in todo:
					obsts.append(side)
			assert len(conns) <= 2
			assert len(obsts) <= 2
			if len(conns) == 2:
				done[x,y] = conns2tile[tuple(conns)]
				new_done.add((x,y))
			elif len(obsts) == 2:
				done[x,y] = obsts2tile[tuple(obsts)]
				new_done.add((x,y))
		todo -= new_done
		if not new_done: break

#	for y in range(size):
#		print(''.join([done.get((x,y), '.') for x in range(size)]))
	times = {
		'#': 0,
		'|': 2,
		'-': 3,
		'F': 5,
		'7': 7,
		'L': 11,
		'J': 13,
	}
	print('Part 1:', sum(times[tile]*(1+y+x*1000) for (x,y),tile in done.items()))

main(sys.stdin)
