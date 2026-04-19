import heapq

class TaskScheduler:
    def __init__(self):
        self.heap = []

    def add_task(self, name, priority):
        # Using negative priority for max heap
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


# -------- MAIN PROGRAM -------- #

scheduler = TaskScheduler()

while True:
    print("\n--- TASK SCHEDULER MENU ---")
    print("1. Add Task")
    print("2. Execute Highest Priority Task")
    print("3. Show All Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter task name: ")
        priority = int(input("Enter priority (higher = important): "))
        scheduler.add_task(name, priority)

    elif choice == '2':
        scheduler.execute_task()

    elif choice == '3':
        scheduler.show_tasks()

    elif choice == '4':
        print("Exiting...")
        break

    else:
        print("Invalid choice! Try again.")