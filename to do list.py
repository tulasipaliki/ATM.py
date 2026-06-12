tasks=[]
while True:
    print("\n--TO DO LIST--")
    print("1.add task")
    print("2.view tasks")
    print("3.delete task")
    print("4.exit")
    choice=int(input("enter choice:"))
    if choice==1:
        task=input("entertask:")
        tasks.append(task)
        print("task added successfully")
    elif choice==2:
        print("###your task###")

        for task in tasks:
            print(task)
    elif choice==3:
        index=int(input("enter the index of task you want to delete..."))
        if index>=len(tasks):
            print("we dont have that task to delete")
        else:
            tasks.pop(index)
        print("task deleted successfully")
    elif choice==4:
        break 
    else:
        print("you have choosen invalid option..please check it once...")

        
