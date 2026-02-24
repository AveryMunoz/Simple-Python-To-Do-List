# Python To-Do List project!!

PendingTasks = []
CompletedTasks = []
print("Welcome to the Python To-Do List!")


def MainApp():
    while (True):
        print("1. I would like to add a task.")
        print("2. I would like to remove a completed task.")
        print("3. I would like to view my pending and completed tasks.")
        print("4. Exit To-Do List")
        choice = input("What would you like to do? (Select 1, 2, 3, or 4): ")
        
        if choice == "1":
            addTasks()
        elif choice == "2":
            removeTasks()
        elif choice == "3":
            viewTasks()
        else:
            print("Thank you for trying to To-Do List!")
            break
    
def addTasks():
    newTask = input("What task would you like to add: ")
    PendingTasks.append(newTask)
    print(f"The task {newTask} has been added to your to do list!")

def removeTasks():
    if not PendingTasks:
        print("There are not current tasks to be removed.")
    else: 
        for i, task in enumerate(PendingTasks, start=1):
            print(f"{i}. {task}")    
        taskRemove = int(input("Select a task from your list of Pending Tasks to remove (Select a number): "))
        completed = PendingTasks.pop(taskRemove - 1)
        CompletedTasks.append(completed)
        print(f"The task {completed} has been completed and removed from your To-Do List!")
    
def viewTasks():
    print(f"Here are your pending tasks {PendingTasks}")
    print(f"Here are your completed tasks {CompletedTasks}")
    
MainApp()
            
                   