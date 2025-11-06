import time
from datetime import datetime


def print_ku():
    current_hour = datetime.now().hour
    count = current_hour % 12
    if count == 0:
        count = 12
    print("Ку " * count)


def main():
    last_hour = -1
    while True:
        now = datetime.now()
        if now.minute == 0 and now.hour != last_hour:
            print_ku()
            last_hour = now.hour
        time.sleep(60)


if __name__ == "__main__":
    main()
