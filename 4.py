import os
import zipfile
import datetime


def make_reserve_arc(source, dest):
    if not os.path.exists(source):
        print("Ошибка: исходный каталог не существует")
        return

    if not os.path.exists(dest):
        os.makedirs(dest)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    source_name = os.path.basename(source)
    archive_name = f"backup_{source_name}_{timestamp}.zip"
    archive_path = os.path.join(dest, archive_name)

    with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, source)
                zipf.write(file_path, arcname)

    print(f"Архив успешно создан: {archive_path}")


if __name__ == "__main__":
    print("Введите путь к каталогу для архивации:")
    source = input().strip()
    print("Введите путь для сохранения архива:")
    dest = input().strip()
    make_reserve_arc(source, dest)
