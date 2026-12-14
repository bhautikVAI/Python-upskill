# Topic 3 - Small command parser using match (needs Python 3.10+)
# It is a tiny todo list:
#   add buy milk
#   list
#   done 1
#   quit

tasks = []

print("Simple todo app. Type 'help' to see commands.")

while True:
    command = input("> ").strip()
    parts = command.split()

    match parts:
        case []:
            # user just pressed enter
            continue

        case ["help"]:
            print("add <task>   add a new task")
            print("list         show all tasks")
            print("done <num>   mark a task as done (removes it)")
            print("quit         exit")

        case ["add", *words] if words:
            task = " ".join(words)
            tasks.append(task)
            print(f"Added: {task}")

        case ["list"]:
            if not tasks:
                print("No tasks yet")
            for num, task in enumerate(tasks, start=1):
                print(f"{num}. {task}")

        case ["done", num] if num.isdigit():
            index = int(num) - 1
            if 0 <= index < len(tasks):
                finished = tasks.pop(index)
                print(f"Done: {finished}")
            else:
                print("No task with that number")

        case ["quit"] | ["exit"]:
            print("Bye!")
            break

        case _:
            print("Unknown command, type 'help'")
