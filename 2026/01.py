from collections import Counter
from math import prod
import sys

def main():
	ids = [x for x, n in Counter(map(int, sys.stdin)).most_common()]
	print('Part 1:', prod(ids[:3]))
	print('Part 2:', prod(ids[-3:]))
main()
