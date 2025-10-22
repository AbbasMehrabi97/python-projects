import json
import datetime
try:
    with open("ToDoList.json", "r") as f:
        ToDoList = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    ToDoList = [] 
while True:
    action = input("enter a to add d to delete s for search l for listing x for saving e to exit = ").lower()
    match action:
        case "a":
            date = datetime.datetime.now().strftime("%Y-%m-%d")
            print("add your to do list items. enter 'e' when done")
            for s in ToDoList:
                if s["date"] == date:
                    print(f"There is already a ToDoList for {date}. You cannot add another.\n")
                    break
            else:
                i = 1
            
                new_item ={
                "date": date
                }
                while True:
                    item = input(f"{i}. ")
                    if item.lower() == "e":
                        break
                    new_item[f"{i}."]= item
                    i=i+1
                ToDoList.append(new_item)
                print("ToDoList added successfully\n")
        case "d":
            dellist = input("Please insert the date of ToDoList want ot delete. like[YYYY-MM-DD] = ")
            found = False
            for s in ToDoList:
                if s["date"] == dellist:
                    ToDoList.remove(s)
                    found = True
                    print(f"{dellist} list deleted\n")
                    break
            if not found:
                print("date not found\n")
        case "s":
            search_date = input("Please insert the date of ToDoList you want ot search. like[year-month-day] ")
            found = False
            for s in ToDoList:
                if s["date"] == search_date:
                     print(f"ToDoList for {search_date}:")
                     for key, value in s.items():
                         if key!= "date":
                             print(f" {key} {value}")
                     found = True
                     break
            if not found:
                print("No ToDoList found for that date.\n")
        case "l":
            if not ToDoList:
                print("No ToDoList found.\n")
            else:
                for s in ToDoList:
                    print(f"\nDate: {s["date"]}")
                    for key, value in s.items():
                        if key != "date":
                            print(f" {key} {value}")
                print()
        
        case "x":
            with open("ToDoList.json", "w") as f:
                json.dump(ToDoList, f, indent=4)
            print("All ToDoLists saved to file\n")
        case "e":

            with open("ToDoList.json", "w") as f:
                json.dump(ToDoList, f, indent=4)
            print("All ToDoLists saved to file\n Exiting ...")
            break
        case _:
            print("try again")