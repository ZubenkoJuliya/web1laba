import os


def human_readable_size(size_bytes):
    units = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']
    unit_index = 0
    while size_bytes >= 1024 and unit_index < len(units) - 1:
        size_bytes /= 1024
        unit_index += 1
    return f"{round(size_bytes)}{units[unit_index]}"


files = [f for f in os.listdir('.') if os.path.isfile(f)]
for fname in files:
    size = os.path.getsize(fname)
    print(f"{fname} {human_readable_size(size)}")
