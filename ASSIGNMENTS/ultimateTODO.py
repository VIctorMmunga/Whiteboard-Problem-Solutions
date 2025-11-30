
# Victor Mmunga 11-01-2025
# Assignment #5
# Ultimate TOdo List Application
# This program lets a user manage tasks across multiple categories:
# Users can add, delete, move, save, and load items.
import sys
import pickle

def printTitleMaterial():
    print("The Ultimate TODO List!")
    print()
    print("By: Victor Mmunga")
    print("[COM S 127 3]")
    print()
def initList():
    todoList = {}
    todoList["backlog"] = []
    todoList["todo"] = []
    todoList["in_progress"] = []
    todoList["in_review"] = []
    todoList["done"] = []
    return todoList
def checkIfListEmpty(todoList):
    if (len(todoList["backlog"]) > 0 or
        len(todoList["todo"]) > 0 or
        len(todoList["in_progress"]) > 0 or
        len(todoList["in_review"]) > 0 or
        len(todoList["done"]) > 0):
        return False
    return True
def saveList(todoList):
    try:
        listName = input("Enter List Name (Exclude .lst Extension): ")
        with open("./" + listName + ".lst", "wb") as pickle_file:
            pickle.dump(todoList, pickle_file)
    except:
        print("ERROR (saveList): ./{0}.lst is not a valid filename!".format(listName))
        sys.exit()
def loadList():
    try:
        listName = input("Enter List Name (Exclude .lst Extension): ")
        with open("./" + listName + ".lst", "rb") as pickle_file:
            todoList = pickle.load(pickle_file)
    except:
        print("ERROR (loadList): ./{0}.lst was not found!".format(listName))
        sys.exit()
    return todoList
def checkItem(item, todoList):
    itemFound = False
    keyName = ""
    index = -1
    for key in todoList:
        if item in todoList[key]:
            itemFound = True
            keyName = key
            index = todoList[key].index(item)
            break
    return itemFound, keyName, index
def addItem(item, toList, todoList):
    itemFound, keyName, index = checkItem(item, todoList)
    if not itemFound:
        todoList[toList].append(item)
        print(f"Added '{item}' to {toList} List")
    else:
        print(f"ERROR: '{item}' already exists in {keyName} at index {index}")
    return todoList
def deleteItem(item, todoList):
    itemFound, keyName, index = checkItem(item, todoList)
    if itemFound:
        todoList[keyName].pop(index)
        print(f"Deleted '{item}' from {keyName} list")
    else:
        print(f"ERROR: '{item}' not found in any list")
    return itemFound, todoList
def moveItem(item, toList, todoList):
    itemFound, todoList = deleteItem(item, todoList)
    if itemFound:
        todoList = addItem(item, toList, todoList)
    else:
        print(f"ERROR: Cannot move '{item}' because it does not exist")
    return todoList
def printTODOList(todoList):
    for key in todoList:
        print(f"{key}: {todoList[key]}")
    print()
def runApplication(todoList):
    while True:
        print("-----------------------------------------------------------------")
        choice = input("APPLICATION MENU: [a]dd to backlog, [m]ove item, [d]elete item, [s]ave list, or [q]uit to main menu?: ")
        print()
        if choice == "a":
            item = input("Enter an item to add to backlog: ")
            todoList = addItem(item, "backlog", todoList)
            printTODOList(todoList)
        elif choice == "m":
            if checkIfListEmpty(todoList):
                print("No items to move")
            else:
                item = input("Enter the item to move: ")
                itemFound, _, _ = checkItem(item, todoList)
                while not itemFound:
                    print(f"ERROR: '{item}' does not exist")
                    item = input("Enter a different item to move: ")
                    itemFound, _, _ = checkItem(item, todoList)
                toList = input("Enter the list to move the item to: ")
                while toList not in todoList:
                    print(f"ERROR: '{toList}' is not a valid list")
                    toList = input("Enter a valid list to move the item to: ")
                todoList = moveItem(item, toList, todoList)
            printTODOList(todoList)
        elif choice == "d":
            if checkIfListEmpty(todoList):
                print("No item to delete")
            else:
                item = input("Enter the item to delete: ")
                _, todoList = deleteItem(item, todoList)
            printTODOList(todoList)
        elif choice == "s":
            saveList(todoList)
            print("Saving List...")
            print()
            printTODOList(todoList)
        elif choice == "q":
            print("Returning to MAIN MENU...")
            print()
            break
        else:
            print("ERROR: Please enter [a], [m], [d], [s], or [q].")
            print()
    return todoList
def main():
    taskOver = False
    printTitleMaterial()
    while not taskOver:
        print("-----------------------------------------------------------------")
        choice = input("MAIN MENU: [n]ew list, [l]oad list, or [q]uit?: ")
        print()
        if choice == "n":
            todoList = initList()
            printTODOList(todoList)
            runApplication(todoList)
        elif choice == "l":
            todoList = loadList()
            printTODOList(todoList)
            runApplication(todoList)
        elif choice == "q":
            taskOver = True
            print("Goodbye!")
            print()
        else:
            print("Please enter [n], [l], or [q]...")
            print()
if __name__ == "__main__":
    main()