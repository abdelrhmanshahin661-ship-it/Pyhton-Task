print("Hello champ \n")
ToDoList = {}
count = 1
f1=open('the list.txt','w')
print("LIGHTNING MCQUEEN'S TO-DO LIST \n be ready for the big race!:")


while True:
    checklist = int(input("1.add a task \n 2.view my to-do list \n 3.Mark a task as done \n 4.remove a task \n 5.Quit\n What is the move champ : "))
    if checklist == 1:
        while True:
            value = str(input(f"Enter value for task {count} (or 'done' to stop): "))
            if value == "done":
              break
            ToDoList[count] = value
            print(f' {value} added!')
            count += 1
            


    elif checklist == 2:
     if not ToDoList:
        print("Nothing on the list yet, champ!")
     else:
        for task_number, task in ToDoList.items():
            if task.endswith(" (done)"):
                status = "(Done)"
            else:
                status = "(Not Done)"
            print(f"{task_number}. {task} is {status}")
    elif checklist == 3:
     for task_number, task in ToDoList.items():
        print(f"{task_number}. {task}")
     MarkDone = int(input("Enter the done task number (if none Enter 0): "))
     if MarkDone in ToDoList:
        if ToDoList[MarkDone].endswith(" (done)"):
            print(f"'{ToDoList[MarkDone]}' is already marked done, champ!")
        else:
            ToDoList[MarkDone] = ToDoList[MarkDone] + " (done)"
            print(f"Keep Going Champ, '{ToDoList[MarkDone]}'!")
     elif MarkDone == 0:
        print("Don't Worry,You Can Get It Done! . Back to main menu.")
     else:
        print("That task number's not on the list, champ.") 

    elif checklist == 4 :
       for task_number, task in ToDoList.items():
            print(f"{task_number}. {task}")
       MarkDone=int(input("Enter the number of the task you want to delete (if none Enter 0): "))
       if MarkDone in ToDoList :
            print(f'{ToDoList[MarkDone]} deleted !')
            del ToDoList[MarkDone]
       elif MarkDone == 0:
            print("No worries champ . Back to main menu")
       else :
            print("That task number's not on the list, champ.") 
    elif checklist == 5 :
       print("You have exited the program champ \n See you soon Champ")
       for task_number, task in ToDoList.items():
        f1.write(f"{task_number}. {task}\n")
       f1.close()
       break
    else :
       print("Enter a valid number champ ")         


       
        



        










