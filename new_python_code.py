import time

def clock_counter(seconds):
    for i in range(1, seconds + 1):
        print(f"Count: {i}")
        time.sleep(1)

if __name__ == "__main__":
    duration = int(input("Enter number of seconds to count: "))
    clock_counter(duration)