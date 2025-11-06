import argparse

parser = argparse.ArgumentParser()
parser.add_argument('numbers', nargs='*', type=int)

args = parser.parse_args()

if len(args.numbers) == 0:
    print('NO PARAMS')
elif len(args.numbers) == 1:
    print('TOO FEW PARAMS')
elif len(args.numbers) > 2:
    print('TOO MANY PARAMS')
else:
    print(sum(args.numbers))
