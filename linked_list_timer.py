
import time
from dataclasses import dataclass


# Task 1: Create a Node
@dataclass
class Node:
    data: int
    next: object = None


n2 = Node(20)
n1 = Node(10, n2)

print(n1.data, "->", n1.next.data, "->", n1.next.next)


# Task 2: Create a Timer class
class Timer:
    def __init__(self):
        self.start_time = None
        self.elapsed_time = 0

    def start(self):
        self.start_time = time.perf_counter()

    def stop(self):
        self.elapsed_time = time.perf_counter() - self.start_time

    def elapsed(self):
        return self.elapsed_time


t = Timer()
t.start()

sum(range(1000000))

t.stop()

print("Time taken:", t.elapsed())
print("Took less than a second:", t.elapsed() < 1)
