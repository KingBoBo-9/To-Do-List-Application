# tasks_to_do = [
#     "to-do1",
#     "to-do2",
#     "to-do3",
#     "to-do4",
#     "to-do5",
#     "to-do6",
#     "to-do7",
#     "to-do8",
#     "to-do9",
# ]
tasks_to_do = []
completed_tasks = []

with open('tasks_to_do.txt') as f:
    for line in f:
        line = line.strip()
        tasks_to_do.append(line)

print("\nTo-do List Menu: ")
print(
    f"1. View Tasks\n2. Add a Task\n3. Mark a task as complete\n4. Remove a task\n5. View completed tasks\n6. Save to-do list\n7. exit"
)



while True:
    user_input = int(input("Enter your choice: "))
    if user_input == 7:  # exit
        break
    elif user_input == 1:  # view tasks / completed tasks
        print("Tasks to do: ")
        for task in tasks_to_do:
            print(task)
    elif user_input == 2:  # add a task
        new_task = input("Enter a new task: ")
        tasks_to_do.append(new_task)
    elif user_input == 3:  # mark a task as complete
        task_to_complete = input("Enter task to complete: ")
        completed_tasks.append(task_to_complete)
        tasks_to_do.remove(task_to_complete)
    elif user_input == 4:  # remove a task
        task_to_remove = input("Enter task to remove: ")
        tasks_to_do.remove(task_to_remove)
    elif user_input == 5:
        print("\nCompleted tasks: ")
        for task in completed_tasks:
            print(task)
    elif user_input == 6:
        with open("tasks_to_do.txt", "w") as f:
            for item in tasks_to_do:
                f.write(item)
                f.write("\n")
