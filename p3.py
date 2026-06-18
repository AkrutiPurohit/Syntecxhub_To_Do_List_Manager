import os
import datetime

def new_list(name):
    with open(f"{name}.txt",'a') as file:
        file.write(f"List created on {datetime.datetime.now()}\n")
    print(f"New list '{name}' created successfully! ✅")

def add_task(name, task):
    if not os.path.exists(f"{name}.txt"):
        print(f"Error: List '{name}' doesn't exist. Create it first! ❌\n")
        return
        
    due_date = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ").strip()
    if not due_date:
        due_date = "No due date"
        
    # Format: Task Name | Status | Due Date
    formatted_line = f"{task} | Pending | {due_date}\n"
    
    with open(f"{name}.txt", 'a') as file:
        file.write(formatted_line)
    print(f"Task added to list '{name}' successfully! ✅\n")

def view_list(name):
    if not os.path.exists(f"{name}.txt"):
        print(f"Error: The list '{name}' does not exist! ❌\n")
        return
        
    print(f"\n--- Viewing list '{name}' ---")
    with open(f"{name}.txt", "r") as file:
        lines = file.readlines()
        
    # Loop through lines, skipping the metadata header line (index 0)
    for i, line in enumerate(lines[1:], start=1):
        # Clean up the newline and split by our separator
        parts = line.strip().split(" | ")
        
        # Safety check: ensure the line actually matches our 3-part format
        if len(parts) == 3:
            task_name, status, due = parts
            status_icon = "✅" if status == "Done" else "⏳"
            print(f"{i}. {task_name} [{status_icon}] - Due: {due}")
        else:
            # This handles your header line or any old-format lines
            print(line.strip())
    print()

def del_task(task,name):
  with open(f"{name}.txt", "r") as file:
    lines = file.readlines()

# 2. Rewrite the file, skipping the line that matches the text
  with open(f"{name}.txt", "w") as file:
    for line in lines:
      if task not in line:
        file.write(line)
  print(f"Task '{task}' deleted from list '{name}' successfully! ✅")

def del_list(lst):
  # Check if the file exists before trying to delete it
    if os.path.exists(f"{lst}.txt"):
        os.remove(f"{lst}.txt")
        print(f"'{lst}.txt' has been deleted successfully.")
    else:
        print(f"Error: '{lst}.txt' does not exist.")

def mark_task_done(task_to_mark, name):
    if not os.path.exists(f"{name}.txt"):
        print(f"Error: The list '{name}' does not exist! ❌\n")
        return

    with open(f"{name}.txt", "r") as file:
        lines = file.readlines()

    updated_lines = []
    found = False

    for line in lines:
        parts = line.strip().split(" | ")
        # Check if this line is a task and matches the name the user wants to mark done
        if len(parts) == 3 and parts[0].lower() == task_to_mark.lower():
            parts[1] = "Done"  # Change status from Pending to Done
            new_line = " | ".join(parts) + "\n"  # Glue it back together
            updated_lines.append(new_line)
            found = True
        else:
            updated_lines.append(line)

    with open(f"{name}.txt", "w") as file:
        file.writelines(updated_lines)

    if found:
        print(f"Task '{task_to_mark}' marked as done! 🎉\n")
    else:
        print(f"Task '{task_to_mark}' not found in the list. ❌\n")

def to_do(o):
  name = None
  if o == 1:
    name = input("Enter the name of the list:")
    new_list(name)
    return 1
  elif o == 2:
    name = input("Enter the name of the list in which you want to add a task:")
    task = input("Enter a task:")
    add_task(name,task)
    return 2
  elif o == 3:
    view = input("Enter the name of list you want to view:")
    view_list(view)
    return 3
  elif o == 4:
    del1 = input("Enter the task you want to delete")
    del2 = input("Enter the list name from which you want to delete the above task:")
    del_task(del1, del2)
    return 4
  elif o == 5:
    del_lst = input("Enter the name of the list you want to delete:")
    del_list(del_lst)
    return 5
  elif o == 6:
    task_name = input("Enter the task name you completed: ")
    list_name = input("Enter the list name: ")
    mark_task_done(task_name, list_name)
  elif o == 7:
    print("Exiting the program 👋")
    return 6
  else:
    print("Invalid option ❌")
    return -1


def main():
  print("Hello, Welcome to our To Do app!!!!")
  while True:
    print("Menu\n1. Create a new list\n2. Add a task\n3. View list\n4. Delete a task\n5. Delete a list\n6. Mark Task as Done\n7. Exit")
    try:
      option = int(input("Enter your option: "))
      to_do(option)
      if option == 7:
        break
    except ValueError:
      print("Please enter a valid number! ❌\n")

if __name__ == "__main__":
    main()