from tasks import show_task_ids,add_task,mark_done,delete_task,show_completed

tasks = []
task_num=0
def main():
    global task_num
    while True:
        user_input = input("\n"
            "Choose from the menu:\n"
            "1. Add task\n"
            "2. Mark task as done\n"
            "3. Show all tasks\n"
            "4. Delete task\n"
            "5. Show only completed tasks\n"
            "6. Show only uncompleted tasks\n"
            "7. Exit\n\n"
            "Your Action: "
        )
    # Add task
        if user_input == "1":
            task_num = add_task(tasks, task_num)

    # Mark as done
        elif user_input == "2":
            show_task_ids(tasks)
            mark_done(tasks)
    # Show all tasks
        elif user_input == "3":
            show_task_ids(tasks)
    # Delete task
        elif user_input == "4":
            show_task_ids(tasks)
            delete_task(tasks)
    # Show only completed
        elif user_input == "5":
            is_done=True
            done_titel="Completed"
            show_completed(tasks, is_done, done_titel)

    # Show only uncompleted
        elif user_input == "6":
            is_done=False
            done_titel="Uncompleted"
            show_completed(tasks, is_done, done_titel)
    # Exit
        elif user_input == "7":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()