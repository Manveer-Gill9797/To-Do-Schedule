import json

tasks=[]
    
def add_task():
    task=input("Enter a Task: ")
    if task.strip()=="":
        print("Task cannot be Empty")
    else:
        tasks.append({"name":task,"done":False})
        save_tasks()

def edit_a_task():
    try:
        edit=input("Select a task!")
        change_edit=int(edit)
        if change_edit>=1 and change_edit<=len(tasks):
            actual_edit=change_edit-1
            ask_edit=input("Type the change!")
            if ask_edit.strip()=="":
                print("Task cannot be Empty")
            else:
                tasks[actual_edit]["name"]=ask_edit
                save_tasks()
        else:
            print("No task with that specific number")
    except ValueError:
        print("Please type a number")

def mark_as_true():
    try:
        ask_task=input("Which Task should be changed as true?")
        change_task=int(ask_task)
        if change_task>=1 and change_task<=len(tasks):
            actual_number=change_task-1
            tasks[actual_number]["done"]=True
            save_tasks()
        else:
            print("No task with that specific number")
    except ValueError:
        print("Please type a number")

def save_tasks():
    with open("tasks.json","w")as file:
        json.dump(tasks,file)

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            tasks.extend(json.load(file))
    except FileNotFoundError:
        pass

def show_tasks():
    if len(tasks)>=1:
        number=1
        for task in tasks:
            if task["done"]:
                mark="✓"
            else:
                mark=" "
            print(number, f"[{mark}]", task["name"])
            number=number+1
    else:
        print("No Tasks Added Yet!")

def delete_task():
    try:
        delete=input("Enter the task number to delete 1,2,3...")
        delete_integer=int(delete)
        if delete_integer>=1 and delete_integer<=len(tasks):
            arrange_number=delete_integer-1
            tasks.pop(arrange_number)
            save_tasks()
        else:
            print("No task with that number")
    except ValueError:
        print("Please type a number")
        
load_tasks()

while True:
    choice=input("1. Add, 2. Show, 3. Delete, 4. Mark a Task as True, 5. Edit a Task, 6.Quit")
    if choice=="1":
         add_task()
    elif choice=="2":
        show_tasks()
    elif choice=="3":
        delete_task()
    elif choice=="4":
        mark_as_true()
    elif choice=="5":
        edit_a_task()
    elif choice=="6":
        break
            
