# to do list python project

tasks = []

while True:
    print("\n TO DO LIST TRACKER ")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task name: ")
        priority = input("Priority (High/Average/Low): ")

        tasks.append([task, priority])

        print("Task saved!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks added yet.")
        else:
            print("\nYOUR TASKS")

            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i][0], "-", tasks[i][1])

    elif choice == "3":
        print("Program Closed")
        break

    else:
        print("Your choice is invalid")