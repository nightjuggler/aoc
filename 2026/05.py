from itertools import product
import re
import sys

def make_append(n):
	return lambda value: value * 10 + n
def make_mult(n):
	return lambda value: value * n
def make_div(n):
	return lambda value: value // n
def make_replace(old, new):
	return lambda value: int(str(value).replace(old, new))
def do_bksp(value):
	return value // 10
def do_oct(value):
	return int(f'{value:o}')
def do_nop(value):
	return value

def part2(actions):
	done = set()
	todo = {0}
	while todo:
		done |= todo
		todo = set(v for n in todo for a in actions if (v := a(n)) < 10_000) - done
	return sum(done)

def main(buttons):
	pattern = re.compile('^\\[(((\\*|/|[0-9]->)?[0-9])|bksp|oct)\\]$')
	actions = [do_nop]
	for button in buttons:
		m = pattern.match(button)
		if not m:
			return f'Not a valid button: {button}'
		button, number, modifier = m.groups()
		if number:
			if not modifier:
				actions.append(make_append(int(number)))
			elif modifier == '*':
				actions.append(make_mult(int(number[1:])))
			elif modifier == '/':
				actions.append(make_div(int(number[1:])))
			else:
				actions.append(make_replace(*number.split('->')))
		elif button == 'bksp':
			actions.append(do_bksp)
		else:
			actions.append(do_oct)
	print('Part 1:', sum(set(a3(a2(a1(0))) for a1, a2, a3 in product(actions, repeat=3))))
	print('Part 2:', part2(actions[1:]))

sys.exit(main(sys.stdin.readline().split()))
