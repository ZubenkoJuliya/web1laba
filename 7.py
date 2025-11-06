import argparse

parser = argparse.ArgumentParser()
parser.add_argument('args', nargs='*')

args = parser.parse_args()

if not args.args:
    print('no args')
else:
    for arg in args.args:
        print(arg)
