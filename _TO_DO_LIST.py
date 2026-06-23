import json
import os

file_name = "todolist.json"

if not os.path.exists(file_name):
    with open(file_name, "w") as file:
        json.dump({"tasks": []}, file)
def load_task():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except:
        return {"tasks": []}
    
def save_task(tasks):
    try:
        with open( file_name , "w" ) as file:
            json.dump(tasks , file)
    except:
        print("\nfailed to save ")

def view_task(tasks):
    task_list = tasks["tasks"]
    if len(task_list)==0:
        print("\nno tasks to be displayed")
    else:
        print("\nyour to do list is : ")
        for indx , task in enumerate(task_list):
            status = "[completed]" if task["complete"] else "[pending]"
            print(f"\n{indx+1}.{task['description']}| {status}")
    
def add_tasks(tasks):
    description = input("\nenter your task : ").strip()
    if description:
        tasks["tasks"].append({"description" :description , "complete" : False})
        save_task(tasks)
    else:
        print("\ndescription cannot be empty")

def mark_complete(tasks):
    view_task(tasks)
    tasknum = int(input("\nenter the task number to mark as complete ").strip())
    if 1<= tasknum <= len(tasks["tasks"]):
        tasks["tasks"][tasknum-1]["complete"]=True
        save_task(tasks)
    else:
        print("invalid number")

def main():
    tasks = load_task()
    

    while True:
        print("\nwhat you want to do . \n1.add tasks \n2.mark complete \n3.view task \n4.exit")
        
        choice = input("\ntell me your choice : ").strip()

        if choice == "1":
            add_tasks(tasks) 
        elif choice == "2":
            mark_complete(tasks)
        elif choice == "3":
            view_task(tasks)
        elif choice == "4":
            break
        else:
            print("give a choice between 1 , 2 , 3 ,4")
        
main()

