import json
from to_do_list_program_functions import (add_task, mark_task, del_task, save_changes, access_list, num_of_tasks)

# greeting and instructions to the user
print("####################### Ayman's To-do list program #######################")
print(""" Welcome.
This program works by writing commands in the console in order to interact with it.
To use the program in the correct way, you should use these commands:
    add -> to add a task to your to-do list
    mark -> to mark a task as completed 
            (mark command deletes the completed task automatically)
    del -> to delete a task without completing it
    access -> to access the to-do list that you have made
    nums -> to get the number of tasks that you have not done yet
    end -> to end the prgoram and close it
    save -> your changes will be saved automatically after each command
    
!!! CAUTIONS !!!
    If you wrote a command that is not from the ones listed above or misspilled
    a command, the program will not do anything, and it will till you that this 
    command is not valid""")
print("############################################################################")
print()

# variable that has the json file name
tasks_dbase = "tasks_data_base.json"

# opening the json file and reading it
with open(tasks_dbase, "r") as see:
    d_base = json.load(see)

# The program
command = input("What do you want to do? ")
while True:
    if command.lower() == 'add':
        add_task()
        save_changes()
        command = input("What do you want to do? ")
    elif command.lower() == 'mark':
        mark_task()
        save_changes()
        command = input("What do you want to do? ")
    elif command.lower() == 'del':
        del_task()
        save_changes()
        command = input("What do you want to do? ")
    elif command.lower() == 'access':
        access_list()
        command = input("What do you want to do? ")
    elif command.lower() == 'nums':
        num_of_tasks()
        command = input("What do you want to do? ")
    elif command.lower() == 'end':
        print("Program is closed")
        break 
    else:
        print()
        print("There is no process called", "(" + command + ")")
        print()
        command = input("What do you want to do? ")
        