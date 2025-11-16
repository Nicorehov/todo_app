def show_task_ids(tasks):
    if not tasks:
        print("No tasks")
        return
    
    priority_order = {"high": 0, "medium": 1, "low": 2}
    tasks.sort(key=lambda t: (priority_order[t["priority"]], t["id"]))


    print("\nAvailable tasks IDs: ")
    for task in tasks:
        status = "done" if task["done"] else "not done"
        print(f'{task["id"]}. {task["title"]} [{status} | {task["priority"]}]')

def add_task(tasks, task_num):
    title = input("Input title: ")
    priority_input = input(
                "\nChoose priority:\n"
                "1. low\n"
                "2. medium\n"
                "3. high\n"
                "Your choice: "
            )
    if priority_input == "1":
        priority = "low"
    elif priority_input == "2":
        priority = "medium"
    elif priority_input == "3":
        priority = "high"
    else:
        print("Invalid priority")
        return task_num
    task = {
            "title": title,
            "done": False,
            "id": task_num,
            "priority": priority
            }   
    tasks.append(task)
    print(f"Task '{title}' added with id [{task['id']}]")
    return task_num + 1

def mark_done(tasks):
    try:
        id_to_do = int(input("Write task id: "))
    except ValueError:
        print("Write a number")
    found = False
    for task in tasks:
        if task["id"] == id_to_do:
            task["done"] = True
            found = True
    if not found:
        print("Invalid task id")

def delete_task(tasks):
    task_to_delete = None
    try:
        id_to_do = int(input("Write task id: "))
    except ValueError:
        print("Write a number")
        return
    for task in tasks:
        if task["id"] == id_to_do:
            task_to_delete = task
    if task_to_delete:
            tasks.remove(task_to_delete)
            print("Task deleted successfuly")
    else:
        print("Invalid task id")

def show_completed(tasks, is_done, done_title):
    found = False
    print(f'{done_title}:\n')
    for task in tasks:
        if task["done"] == is_done:
            print(f'{task["id"]}. {task["title"]} [{task["priority"]}]')
            found = True
    if not found:
        print(f"No {done_title.lower()} tasks")
