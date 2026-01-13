#view completed tasks 


tasks_to_do = ['Buy a chicken', 'Cook dinner', 'Open a bakery']
completed_tasks = []

print('\nTo-do List Menu: ')
print(f'1. View Tasks\n2. Add a Task\n3. Mark a task as complete\n4. Remove a task\n5. Exit\n')

while True:
    user_input = int(input('Enter your choice: '))
    if user_input == 5: #exit
        break
    elif user_input == 1: #view tasks / completed tasks
        print('Tasks to do: ')
        for task in tasks_to_do:
            print(task)
        print('\nCompleted tasks: ')
        for task in completed_tasks:
            print(task)
    elif user_input == 2: #add a task
        new_task = input('Enter a new task: ')
        tasks_to_do.append(new_task)
    elif user_input == 3: #mark a task as complete
        task_to_complete = input('Enter task to complete: ')
        completed_tasks.append(task_to_complete)
        tasks_to_do.remove(task_to_complete)
    elif user_input == 4:  #remove a task
        task_to_remove = input('Enter task to remove: ')
        tasks_to_do.remove(task_to_remove)