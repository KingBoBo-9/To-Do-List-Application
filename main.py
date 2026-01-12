
to_dos = []

print('To-do List Menu: ')
print(f'1. View Tasks\n2. Add a Task\n3. Remove a Task\n4. Exit')

while True:
    user_input = int(input('Enter your choice: '))
    if user_input == 4: #exit
        break
    elif user_input == 1: #view tasks
        for task in to_dos:
            print(task)
    elif user_input == 2: #add a task
        new_task = input('Enter a new task: ')
        to_dos.append(new_task)
    elif user_input == 3: #remove a task
        task_to_remove = input('Enter task to remove: ')
        to_dos.remove(task_to_remove)