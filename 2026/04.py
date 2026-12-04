from collections import Counter
from itertools import product
import sys

def solve(code):
	n = len(code)
	for i in range(2, n+1):
		if (code[:i]*(n//i+1))[:n] == code:
			return i
	return None # Should never get here!

def part1(codes):
	result = 0
	for code in codes:
		code = code.rstrip('?')
		if not code:
			result += 1
			continue
		c = Counter(code)
		q = c.pop('?', 0)
		u = len(c)
		if u == 1:
			result += 1
			continue
		if not q:
			result += solve(code)
			continue
		i = 0
		s = []
		qi = []
		for section in code.split('?'):
			s.append(section)
			if section:
				i += 1
				s.append('')
			qi.append(i)
			i += 1
		qi.pop()
		min_n = len(code)
		for colors in product(c, repeat=q):
			for i, color in zip(qi, colors, strict=True):
				s[i] = color
			n = solve(''.join(s))
			if n < min_n:
				min_n = n
		result += min_n
	return result

def solve2(code, c2i):
	code = [c2i[c] for c in code]
	for n in range(1, len(code)+1):
		pq = [0]*n
		for i, c in enumerate(code[n:], start=n):
			i %= n
			if p := code[i]:
				if c and p != c: break
			elif c:
				if p := pq[i]:
					if p != c: break
				else:
					pq[i] = c
		else:
			return n
	return None # Should never get here!

def main(codes):
	codes = [code.strip() for code in codes]
	assert all(len(code) > 0 and code.strip('?roygbv') == '' for code in codes)

#	print('Part 1:', part1(codes))

	c2i = {c: i for i, c in enumerate('?roygbv')}
	print('Part 1:', sum(solve2(code, c2i) for code in codes))
	print('Part 2:', solve2(''.join(codes).rstrip('?'), c2i))

main(sys.stdin)
