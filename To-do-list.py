tasks = []
def add_task ():
    #add a new task to to-do list.
    task = input("Enter a new task :")
    tasks.append(task)
    print("Task added succesfully.")

def view_tasks():  
    #view the tasks in the to-do list
    if len(tasks)==0:
        print("no tasks")
    else:
        print("list of tasks:")
        for i,task in enumerate(tasks):
            print(f'{i+1}.{tasks} ')

def delete_task ():
    # delete a task from the to-do-list
    if len(tasks)==0:
        print("no tasks to delete.")
    else:
        print('Tasks:')
        for i , task in enumerate (tasks):
            print(f'{i+1}.{task} ') 
        choice = int(input("Enter the task number to delete:"))

        if 0 < choice <= len(tasks):
            del tasks[choice-1]
            print("task deleted successfully")
        else:
            print("Invalid task no. :")


def main():
    #Run the command-line to-do list application.

    while True:
        print('\n===== To-Do List Application =====')
        print("1. Add task")
        print('2. view task')
        print('3. Delete task')
        print('4. Quit')

        choice = int(input("Enter your choice:"))
        if choice == 1:
            add_task()
        elif choice == 2:
            view_tasks()
        elif choice == 3:
            delete_task()
        elif choice == 4:
            print("Thank you for using the To-Do-List Application.")
            break
        else:
            print('Invalid choice. Please try again.')

if __name__ == "__main__":
    main()
                    

          




