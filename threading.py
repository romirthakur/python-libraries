import threading
import time

def print_number():
    for i in range(5):
        print(f"number:{i}")
def print_letter():
    for letter in "abcd":
        print(f"letter:{letter}")

t=time.time()
print_letter()
print_number()