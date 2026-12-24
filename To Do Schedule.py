tasks=[]

def add_task():
    task=input("Enter a Task: ")
    tasks.append(task)

def show_tasks():
    number=1
    for task in tasks:
        print(number,task)
        number=number+1

def delete_task():
    try:
        delete=input("Enter the task number to delete 1,2,3...")
        delete_integer=int(delete)
        arrange_number=delete_integer-1
        if arrange_number>=1 and arrange_number<=len(tasks):
            tasks.pop(arrange_number)
        else:
            print("No task with that number")
    except ValueError:
        print("Please type a number")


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
            
