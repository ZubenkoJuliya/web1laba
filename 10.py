import argparse


def format_text_block(frame_height, frame_width, filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()
    except Exception as e:
        return str(e)

    lines = []
    for line in text.split('\n'):
        while len(line) > frame_width:
            lines.append(line[:frame_width])
            line = line[frame_width:]
        lines.append(line)

    result = '\n'.join(lines[:frame_height])
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--frame-height', type=int, default=10)
    parser.add_argument('--frame-width', type=int, default=80)
    parser.add_argument('filename')

    args = parser.parse_args()

    formatted_text = format_text_block(args.frame_height, args.frame_width, args.filename)
    print(formatted_text)


if __name__ == "__main__":
    main()
