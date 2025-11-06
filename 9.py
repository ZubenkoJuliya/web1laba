import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--sort', action='store_true')
parser.add_argument('key_value', nargs='*')

args = parser.parse_args()

key_value_pairs = []

for item in args.key_value:
    if '=' in item:
        key, value = item.split('=', 1)
        key_value_pairs.append((key, value))

if args.sort:
    key_value_pairs.sort(key=lambda x: x[0])

for key, value in key_value_pairs:
    print(f"Key: {key} Value: {value}")
