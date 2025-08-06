import json

# variable that has the json file name
tasks_dbase = "tasks_data_base.json"

# opening the json file and reading it
with open(tasks_dbase, "r") as see:
    d_base = json.load(see)

# mutating the list, and adding tasks
def add_task():
    print()
    add = input("Add a task here: ")
    d_base.append(add)
    print("(" + add + ")", "has been added successfully")
    print()

# marking a task as complete
def mark_task():
    print()
    for n,elem in enumerate(d_base):
        print(f'{n+1}. {elem}')
    print()
    try:
        look = int(input("Enter the number of the task you want to mark: "))
        task_in_nums = d_base[look-1]
        print(task_in_nums,"is completed")
        d_base.remove(task_in_nums)
        print()
    except (ValueError, IndexError):
        print()
        print("Can't execute. Please enter a valid input")
        print()

# deleting a task (without completing it)
def del_task():
    print()
    for n,elem in enumerate(d_base):
        print(f'{n+1}. {elem}')
    print()
    try:
        look2 = int(input("Enter the number of the task you want to delete: "))
        task_in_nums2 = d_base[look2-1]
        print("Are you sure you want to delete", "(" + task_in_nums2 + ")", "?")
        del_confirmation = input("Confirm: ")
        if del_confirmation.lower() == "yes":
            print(task_in_nums2, "has been deleted successfully")
            d_base.remove(task_in_nums2)
        elif del_confirmation.lower() == "no":
            print("Deletion canceled!")
        print()
    except (ValueError, IndexError):
        print()
        print("Can't execute. Please enter a valid input")
        print()

# writing our changes into the json file
def save_changes():
    with open(tasks_dbase, "w") as see:
        json.dump(d_base, see, indent=2)

# accessing the user's tasks
def access_list():
    print()
    for n,elem in enumerate(d_base):
        print(f'{n+1}. {elem}')
    print()

# counting how many not done tasks do we have
def num_of_tasks():
    print()
    print(f"There are {len(d_base)} tasks that are not done yet")
    print()

