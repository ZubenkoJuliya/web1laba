import os


def format_size(size_bytes):
    if size_bytes == 0:
        return "0Б"

    size_names = ["Б", "КБ", "МБ", "ГБ"]
    i = 0
    size = size_bytes

    while size >= 1024 and i < len(size_names) - 1:
        size /= 1024
        i += 1

    return f"{size:.0f}{size_names[i]}"


def get_directory_size(path):
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            try:
                total_size += os.path.getsize(filepath)
            except (OSError, FileNotFoundError):
                continue
    return total_size


def main():
    path = input().strip()

    if not os.path.exists(path):
        return

    directory_sizes = []

    for item in os.listdir(path):
        item_path = os.path.join(path, item)
        if os.path.isdir(item_path):
            size = get_directory_size(item_path)
            directory_sizes.append((item, size))

    directory_sizes.sort(key=lambda x: x[1], reverse=True)

    for i, (name, size) in enumerate(directory_sizes[:10]):
        size_str = format_size(size)
        print(f"{name} - {size_str}")


if __name__ == "__main__":
    main()
