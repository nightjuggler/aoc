from math import sqrt
import re
import sys

# seedlen + n(n+1)/2 = pos
# n(n+1)/2 + (seedlen-pos) = 0
# nn + n + 2*(seedlen-pos) = 0
# axx + bx + c = 0
# x = (-b +- sqrt(bb-4ac))/2a
# n = (-1 +- sqrt(1-4c))/2
# 1-4c = 1 - 4*2*(seedlen-pos) = 1 + 8*(pos-seedlen)
# n = (sqrt(1+8*(pos-seedlen))-1)/2

def solve(seed, pwlen, start):
	seedlen = len(seed)
	assert seedlen > 1
	password = []
	for pos in range(start, start+pwlen):
		while pos > seedlen:
			pos -= seedlen
			n = int((sqrt(1+8*(pos-1))-1)/2)
			base = n*(n+1)//2
			pos = n + (n+1) - (pos-base) + 1
		password.append(seed[pos-1])
	return ''.join(password)

def main(config):
	m = re.fullmatch('Seed: ([a-z]+)\n'
		'Password start: ([1-9][0-9]*)\n'
		'Password length: ([1-9][0-9]*)', config.read().strip())
	if not m:
		return 'The input doesn\'t match the expected pattern!'
	seed, start, pwlen = m.groups()
	start = int(start)
	pwlen = int(pwlen)

	print('Part 1:', solve(seed, pwlen, start))
	print('Part 2:', solve(seed, pwlen, start + 100_000_000_000_000))

sys.exit(main(sys.stdin))
