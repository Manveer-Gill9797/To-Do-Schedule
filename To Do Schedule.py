import json

tasks=[]
    
def add_task():
    task=input("Enter a Task: ")
    tasks.append(task)
    save_tasks()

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
    number=1
    for task in tasks:
        print(number,task)
        number=number+1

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
    choice=input("1. Add, 2. Show, 3. Delete, 4. Quit")
    if choice=="1":
         add_task()
    elif choice=="2":
        show_tasks()
    elif choice=="3":
        delete_task()
    elif choice=="4":
        break
            
