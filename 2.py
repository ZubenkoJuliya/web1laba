import zipfile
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


def print_zip_structure(zip_path):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_file:
            file_list = zip_file.namelist()

            if not file_list:
                return

            file_list.sort()

            for file_path in file_list:
                if file_path.endswith('/') and file_path.count('/') == 1:
                    continue

                level = file_path.count('/')
                if file_path.endswith('/'):
                    level -= 1

                indent = "  " * level
                name = os.path.basename(file_path.rstrip('/'))

                if not name:
                    continue

                file_info = zip_file.getinfo(file_path)

                if file_path.endswith('/'):
                    print(f"{indent}{name}")
                else:
                    size_str = format_size(file_info.file_size)
                    print(f"{indent}{name} {size_str}")

    except zipfile.BadZipFile:
        return
    except FileNotFoundError:
        return


if __name__ == "__main__":
    zip_path = input().strip()
    print_zip_structure(zip_path)
