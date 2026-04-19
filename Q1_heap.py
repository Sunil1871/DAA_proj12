import heapq
import time
import random

class TaskScheduler:
    def __init__(self):
        self.heap = []

    def add_task(self, name, priority):
        # Using negative priority for max heap [cite: 59, 82]
        heapq.heappush(self.heap, (-priority, name))
        print(f"[ADDED] {name} with priority {priority}")

    def execute_task(self):
        if not self.heap:
            print("[EMPTY] No tasks to execute")
            return
        priority, name = heapq.heappop(self.heap)
        print(f"[EXECUTED] {name} with priority {-priority}")

    def show_tasks(self):
        if not self.heap:
            print("[EMPTY] No tasks available")
            return
        print("\n[CURRENT TASKS]")
        for p, n in sorted(self.heap):
            print(f"{n} (Priority: {-p})")

def run_experimental_comparison():
    print("\n--- EXPERIMENTAL EVALUATION (Heap vs Sorted Array) ---")
    n_values = [1000, 5000, 10000]
    for n in n_values:
        data = [random.randint(1, 1000) for _ in range(n)]
        
        # Heap Test (O(log n)) [cite: 73, 74]
        start = time.time()
        h = []
        for x in data: heapq.heappush(h, -x)
        for _ in range(n): heapq.heappop(h)
        heap_time = time.time() - start
        
        # Sorted Array Test (O(n)) [cite: 12, 208]
        start = time.time()
        arr = []
        for x in data:
            arr.append(x)
            arr.sort(reverse=True)
        for _ in range(n): arr.pop(0)
        array_time = time.time() - start
        
        print(f"N={n} | Heap: {heap_time:.4f}s | Sorted Array: {array_time:.4f}s")

# -------- MAIN PROGRAM -------- #
scheduler = TaskScheduler()
while True:
    print("\n--- TASK SCHEDULER MENU ---")
    print("1. Add Task")
    print("2. Execute Highest Priority Task")
    print("3. Show All Tasks")
    print("4. Run Experimental Comparison")
    print("5. Exit")

    choice = input("Enter choice: ")
    if choice == '1':
        name = input("Task name: ")
        priority = int(input("Priority: "))
        scheduler.add_task(name, priority)
    elif choice == '2':
        scheduler.execute_task()
    elif choice == '3':
        scheduler.show_tasks()
    elif choice == '4':
        run_experimental_comparison()
    elif choice == '5':
        break