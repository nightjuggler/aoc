import argparse
from collections import defaultdict
import re
import sys

def read_input(lines):
	n = '[1-9][0-9]*'
	pattern = re.compile(f'^{n}-{n}(?:,{n})*$')
	lights = defaultdict(set)
	for line_num, line in enumerate(lines, start=1):
		if not pattern.match(line):
			sys.exit(f'Line {line_num} doesn\'t match pattern!')
		n1, n2 = line.split('-')
		n1 = int(n1)
		c1 = lights[n1]
		for n2 in n2.split(','):
			n2 = int(n2)
			assert n2 not in c1
			c1.add(n2)
			c2 = lights[n2]
			assert n1 not in c2
			c2.add(n1)
	return lights

def part1(lights):
	counts = defaultdict(set)
	for n, c in lights.items():
		counts[len(c)].add(n)
	assert set(counts) == {2,3,4} # Lights should have either 2, 3 or 4 connections (corners, edges, interior)
	assert len(counts[2]) == 4 # There should be exactly four corners
	n1 = counts[2].pop()
	n2, p1 = lights.pop(n1)
	lights[p1].remove(n1)
	row0 = [n1]
	row1 = []
	while True:
		row1.append(p1)
		row0.append(n2)
		n2c = lights.pop(n2)
		n2c.remove(n1)
		p1c = lights[p1]
		if len(n2c) == 1:
			m1, = n2c
			m1c = lights[m1]
			m1c.remove(n2)
			m1c.remove(p1)
			p1c.remove(m1)
			row1.append(m1)
			break
		m1, m2 = n2c
		n1 = n2
		m1c = lights[m1]
		m2c = lights[m2]
		if p1 in m1c:
			m1c.remove(n2)
			m1c.remove(p1)
			p1c.remove(m1)
			p1 = m1
			n2 = m2
		else:
			m2c.remove(n2)
			m2c.remove(p1)
			p1c.remove(m2)
			p1 = m2
			n2 = m1

	rows = [row0, row1]
	while True:
		n = row1[0]
		if len(lights[n]) == 0:
			assert all(len(lights.pop(n)) == 0 for n in row1)
			assert not lights
			break
		row2 = []
		p1 = None
		for n in row1:
			p2, = lights.pop(n)
			row2.append(p2)
			lights[p2].remove(n)
			if p1:
				lights[p1].remove(p2)
				lights[p2].remove(p1)
			p1 = p2
		rows.append(row2)
		row1 = row2
	return rows

def part2(n2xy, example):
	if example:
		tx1,ty1 = 11,20
		tx2,ty2 = 10,22
		tx3,ty3 = 12,20
		tid = 7
	else:
		tx1,ty1 = 47,30
		tx2,ty2 = 29,59
		tx3,ty3 = 56,35
		tid = 2026

	d12 = tx1-tx2,ty1-ty2
	d13 = tx1-tx3,ty1-ty3
	d23 = tx2-tx3,ty2-ty3

	transforms = [
		lambda x, y: (x, y),   # default
		lambda x, y: (x, -y),  # flip horz, same as rot 180 + flip vert
		lambda x, y: (-x, y),  # flip vert, same as rot 180 + flip horz
		lambda x, y: (-x, -y), # rot 180
		lambda x, y: (y, x),   # rot 90 + flip vert, same as rot 270 + flip horz
		lambda x, y: (y, -x),  # rot 270
		lambda x, y: (-y, x),  # rot 90
		lambda x, y: (-y, -x), # rot 90 + flip horz, same as rot 270 + flip vert
	]
	def tf(x,y,f,dx,dy):
		x,y = f(x,y)
		return x+dx,y+dy

	x1,y1 = n2xy[1]
	x2,y2 = n2xy[2]
	x3,y3 = n2xy[3]
	for f in transforms:
		fx1,fy1 = f(x1,y1)
		fx2,fy2 = f(x2,y2)
		fx3,fy3 = f(x3,y3)
		if (fx1-fx2,fy1-fy2) == d12 and (fx1-fx3,fy1-fy3) == d13 and (fx2-fx3,fy2-fy3) == d23:
			dx = tx1-fx1
			dy = ty1-fy1
			assert tf(x1,y1,f,dx,dy) == (tx1,ty1)
			assert tf(x2,y2,f,dx,dy) == (tx2,ty2)
			assert tf(x3,y3,f,dx,dy) == (tx3,ty3)
			x,y = n2xy[tid]
			x,y = tf(x,y,f,dx,dy)
			return f'{x},{y}'
	return None

def main():
	args = argparse.ArgumentParser(allow_abbrev=False)
	args.add_argument('-x', '--example', action='store_true')
	args = args.parse_args()

	filename = 'data/06.' + ('example' if args.example else 'input')
	with open(filename) as f:
		lights = read_input(f)

	rows = part1(lights)
	size = len(rows)
	assert all(len(row) == size for row in rows)

	print('Part 1:', rows[size//2][size//2])

	start = -(size//2)
	n2xy = {n: (x,y)
		for y, row in enumerate(rows, start=start)
		for x, n in enumerate(row, start=start)}

	print('Part 2:', part2(n2xy, args.example))
main()
