# ===== Importing external modules ===========
import csv
import datetime
import os


# ==== Login Section ====
# Define a log in function
def log_in():
    '''
    Nested function that allows the user to log in
    Read username and password from the user.txt file
    Use a dictionary to store usernames and passwords
    Use while loop to validate username and password
    Functions:
        1. load_users() -> read the file and return the
                        a dictionary
        2. validate_login() -> checks if the user inputs match the username
                            and password from user.txt
        3. return the username to access it later.
    '''
    user_info = []

    def load_user():
        try:
            with open("user.txt", "r") as file:
                reader = csv.reader(file, skipinitialspace=True)
                for row in reader:
                    # Skip blank lines
                    if not row:
                        continue
                    username = row[0].strip()
                    password = row[1]
                    # Append a dictionary to a list
                    user_info.append({
                        "username": username,
                        "password": password
                    })
        # Display a message if the file was not found
        except FileNotFoundError as e:
            print(f"The file {e} does not exist.")
        return user_info
    user_info = load_user()

    def validate_login():
        # Get username and password
        valid_input = False
        while not valid_input:

            username = input("Enter username: ").strip()
            password = input("Enter password: ")

            for user in user_info:
                if (
                    username == user["username"] and
                    password == user["password"]
                ):
                    global current_user
                    current_user = username
                    print("Log in successful!")
                    valid_input = True
                    return username

            # Display a message if the input is incorrect
            else:
                print("Invalid password or username. Please try again.")
    validate_login()


# Define a function that displays admin menu
def admin_menu():
    '''
    Display all the available menu options for admin
    '''
    print("\n========== WELCOME TO TASKS MANAGER SYSTEM ==========")
    print("Select one of the following options:")
    print("r - register a user.")
    print("a - add task.")
    print("va - view all task.")
    print("vm - view my tasks.")
    print("vc - view completed tasks.")
    print("del - delete tasks.")
    print("ds - display statistics ")
    print("gr - generate reports ")
    print("e - exit.")


# Define a function that displays non-admin menu
def non_admin_menu():
    '''
    Display all the available menu options for non-admin users
    '''
    print("\n========== WELCOME TO TASKS MANAGER SYSTEM ==========")
    print("Select one of the following options:")
    print("a - add task.")
    print("va - view all task.")
    print("vm - view my tasks.")
    print("e - exit.")


# Define a function that register a new user
def register_user():
    '''
    - Open user.txt and load usernames to a list
    - Request input of a new username
    -Check if the username already exist, if yes prompt the user for a
    - different username, if no get password.
    - Request input of a new password
    - Request input of password confirmation
    - Check if the new password and confirmed password are the same
    - If that's true, add them to the user.txt file, otherwise
    - display a message
    '''
    # Load usernames to usernames list
    usernames = []
    try:
        with open("user.txt", 'r') as file:
            for line in file:
                username = line.strip().split(",")
                usernames.append(username)
    except FileNotFoundError as e:
        print(f"File {e} does not exist.")

    # While the username exist
    exists = True
    while exists:
        username = input("Enter username: ").strip().lower()
        for i in range(len(usernames)):
            if username == usernames[i][0].strip().lower():
                print(
                    f"{username.title()} already exists."
                    " Please enter a different username."
                )
                break

        # break the loop if username is new
        else:
            exists = False
    # get password
    password = input("Enter password: ")

    # password confirmation
    confirm_password = input("Confirm your password: ")

    # validate
    while confirm_password != password:
        print(
            "Your password do not match."
            "Please re-enter your confirmation password."
        )
        confirm_password = input("Confirm your password: ")

    # Save to user.txt file
    try:
        with open("user.txt", "a+", newline="") as file:
            # Move to teh end of the file
            file.seek(0, 2)

            # Check whether the file contains data
            if file.tell() > 0:
                file.seek(file.tell() - 1)
                last_character = file.read(1)

                # Add a new line if necessary
                if last_character != "\n":
                    file.write("\n")

            file.write(f"{username}, {password}\n")

        # Display a message if file doesn't exist
    except FileExistsError as e:
        print(f"File {e} does not exist.")

    # display a success message
    print(f"\n{username.title()} was successfully added.")


# Define a function that allows user to add a task
def add_task():
    '''
    - Request user to enter the username of the person whom the task is
      assigned to
    - Check if the username exist in the file, if true, move to the next input,
    otherwise, prompt the user to re-enter the username
    - Request the title of the task
    - Request the description of the task
    - Request the due date of the task
    - Get the current date
    - Add the task to the file tasks.txt
    - Assume the task isn't yet completed.
    '''

    # populate registered usernames from user.txt to users list
    users = []
    try:
        with open("user.txt", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                user = row[0]
                users.append(user)
    except FileNotFoundError as e:
        print(f"File {e} does not exist.")

    while True:
        username = input(
            "Enter the username of the person you want to "
            " assign the task to: "
        ).strip().lower()
        # Break if username exist
        if username in users:
            break
        # Display a message if username does not exist
        else:
            print(f"User {username} does not exist. Please try again.")

    title_task = input("Enter the title of the task: ")
    description = input("Enter the description of the task: ")
    task_completion = "No"

    current_date = datetime.date.today()
    while True:
        due_date = input("Enter the due-date of the task (yyyy-mm-dd): ")

        try:
            due_date = datetime.datetime.strptime(
                due_date, "%Y-%m-%d"
            ).date()

            if due_date < current_date:
                print("The due date cannot be in the past.")
                continue

            break

        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")

    # Save the task to tasks.txt
    try:
        with open("tasks.txt", "+a", newline="") as file:
            # Move to the end of the file
            file.seek(0, 2)

            # Check whether the file contains data
            if file.tell() > 0:
                file.seek(file.tell() - 1)
                last_character = file.read(1)

                # Add a new line if necessary
                if last_character != "\n":
                    file.write("\n")

            file.write(
                f"{username}, {title_task}, {description}, "
                f"{current_date.strftime('%d %b %Y')}, "
                f"{due_date.strftime('%d %b %Y')}, {task_completion}\n"
            )

    except OSError as e:
        print(f"An error occurred while saving the task: {e}")

    # Display success message
    print(f"{title_task} was added successfully!")


# Define a function that views all the tasks in a table form
def view_all_tasks():
    '''
    - Read file tasks.txt
    - Display tasks in a formated way
    '''
    try:
        with open("tasks.txt", "r") as file:
            for index, line in enumerate(file):
                if not line.strip():
                    continue
                # Split the line where there is comma and space\
                task = line.strip().split(", ")
                print(f"\n{'TASK: '}{index + 1}")
                print(f"{'-' * 40}")
                print(f"Task: {task[1]}")
                print(f"Assigned to: {task[0]}")
                print(f"Date assigned: {task[3]}")
                print(f"Due date: {task[4]}")
                print(f"Task complete? {task[5]}")
                print(f"Task description: {task[2]}")
                print("-" * 40)
    except FileNotFoundError as e:
        print(f"File {e} does not exist.")


# define a function that allows the user to view their task
current_user = None


def view_my_task():
    '''
    - Read the task.txt and load all the user tasks to a list 'tasks'
    display the content in a formated way
    - Check if the username is the same as the current user logged in,
    if they're the same, display their tasks with corresponding number,
    - Ask them to select a specific task by entering its number, they should
    enter -1 to go back to menu
    - if a specific task is selected, ask if they want to mark task as complete
    or no, and ask if they want to edit the task, they can only edit
    the username to whom the task is assigned to or due date of the task
    - They can only edit the task that hasn't been completed.
    '''

    # Load tasks to a list
    tasks = []
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task = line.strip().split(", ")
                tasks.append(task)
    except FileNotFoundError as e:
        print(f"\nFile {e} does not exist.")

    # Display all the tasks
    index = 0
    current_user_tasks = []
    for task in tasks:
        if task[0] == current_user:
            print(f"\n{'TASK: '}{index + 1}")
            print(f"{'-' * 40}")
            print(f"Task: {task[1]}")
            print(f"Assigned to: {task[0]}")
            print(f"Date assigned: {task[3]}")
            print(f"Due date: {task[4]}")
            print(f"Task complete? {task[5]}")
            print(f"Task description: {task[2]}")
            print("-" * 40)
            index += 1
            current_user_tasks.append(task)

    # Ask the user to select either a specific task
    not_done = True
    while not_done:
        try:
            select_task = int(input(
                "Enter the number of the task you want to select "
                "(or -1 to go back to main menu): "
            ))

            if select_task == -1:
                print("Back to main menu...")
                not_done = False
            elif 0 <= (select_task - 1) <= len(current_user_tasks) - 1:
                # retrieve task selected
                selected_task = current_user_tasks[select_task - 1]

                # Display a short menu
                while True:
                    try:
                        print(f"\n{'-' * 80}")
                        user_choice = int(input(
                            "What would you like to do?\n"
                            "1. Mark task as complete\n"
                            "2. Edit task\n"
                            "3. Return to select task menu\n"
                            "Enter your choice: "
                        ))

                        # Mark task as complete
                        if user_choice == 1:
                            if selected_task[5].title() == "Yes":
                                print(
                                    "\nThe task was completed. "
                                    "Please select another task."
                                )
                                break
                            else:
                                selected_task[5] = "Yes"
                                # Save changes
                                try:
                                    with open("tasks.txt", "w") as file:
                                        for task in tasks:
                                            file.write(", ".join(task) + "\n")
                                    print(
                                        "\nChanges were saved successfully!"
                                    )

                                    # return to task selection
                                    break
                                except OSError as e:
                                    print(
                                        f"There was an error when writing "
                                        f"the file: {e}"
                                    )

                        # Edit task
                        elif user_choice == 2:
                            if selected_task[5].lower() == "yes":
                                print("This task has already been completed "
                                      "and cannot be edited")
                            else:

                                # Display edit task menu
                                while True:
                                    try:
                                        print(
                                            "\n======= EDIT TASK MENU ========")
                                        menu = int(
                                            input(
                                                "1. Edit assigned username\n"
                                                "2. Edit due date\n"
                                                "3. Edit both username and due date\n"
                                                "4. Return to previous menu\n"
                                                "Enter your choice: "))

                                        # Edit assigned username
                                        if menu == 1:
                                            # Get usernames from user.txt
                                            users = []
                                            try:
                                                with open("user.txt", "r") as file:
                                                    for line in file:
                                                        user = line.strip().split(",")
                                                        users.append(user[0])
                                            except FileNotFoundError as e:
                                                print(
                                                    f"File {e} does not exist.")

                                            # Get username
                                            not_found = True
                                            while not_found:
                                                username = input(
                                                    "Enter the new username "
                                                    "you want to assign "
                                                    "to this task: "
                                                ).strip().lower()

                                                # Check if username exist
                                                if username in users:
                                                    selected_task[0] = username

                                                    # Save changes
                                                    try:
                                                        with open(
                                                            "tasks.txt", "w"
                                                        ) as file:
                                                            for task in tasks:
                                                                file.write(
                                                                    ", ".join(
                                                                        task
                                                                    ) + "\n"
                                                                )
                                                            print(
                                                                "\nUsername was "
                                                                "successfully "
                                                                "saved."
                                                            )

                                                            # Return to
                                                            # previous menu
                                                            not_found = False
                                                    except OSError as e:
                                                        print(
                                                            f"There was an "
                                                            "error when "
                                                            "writing"
                                                            f"file: {e}"
                                                        )
                                                else:
                                                    print(
                                                        "The username you entered "
                                                        "is not registered."
                                                    )
                                        # Edit due date
                                        elif menu == 2:
                                            # get due date from selected task
                                            current_date = datetime.date.today()

                                            # get a valid new due date
                                            while True:
                                                try:
                                                    date = input(
                                                        "Enter a new due date "
                                                        "(i.e. 05 Dec 2026): "
                                                    )

                                                    new_due_date = (
                                                        datetime.datetime.strptime(
                                                            date, "%d %b %Y"
                                                        ).date()
                                                    )

                                                    # compare date
                                                    if new_due_date < current_date:
                                                        print(
                                                            "New due date cannot "
                                                            "be previous date."
                                                        )
                                                        continue
                                                    else:
                                                        selected_task[4] = (
                                                            new_due_date.strftime(
                                                                "%d %b %Y"
                                                            )
                                                        )

                                                        # save changes
                                                        try:
                                                            with open(
                                                                "tasks.txt", "w"
                                                            ) as file:
                                                                for task in tasks:
                                                                    file.write(
                                                                        ", ".join(
                                                                            task
                                                                        ) + "\n"
                                                                    )
                                                        except OSError as e:
                                                            print(
                                                                "There was an "
                                                                "error when "
                                                                "writing file:"
                                                                f" {e}"
                                                            )

                                                        # success message
                                                        print(
                                                            "New due date was "
                                                            "saved successfully."
                                                        )

                                                        # return to edit task
                                                        # menu
                                                        break
                                                except ValueError:
                                                    print(
                                                        "Invalid date format. "
                                                        "Please use 05 Dec 2026."
                                                    )

                                        # Edit both username and due date
                                        elif menu == 3:
                                            not_done = True
                                            while not_done:

                                                # Get usernames from user.txt
                                                users = []
                                                try:
                                                    with open(
                                                        "user.txt", "r"
                                                    ) as file:
                                                        for line in file:
                                                            user = (
                                                                line.strip().split(
                                                                    ","
                                                                )
                                                            )
                                                            users.append(
                                                                user[0])
                                                except FileNotFoundError as e:
                                                    print(
                                                        f"File {e} does"
                                                        " not exist."
                                                    )

                                                # get username
                                                not_found = True
                                                while not_found:
                                                    username = input(
                                                        "Enter the username "
                                                        "you want "
                                                        "to assign to this task: "
                                                    ).strip().lower()

                                                    # Check ig username exist
                                                    if username in users:
                                                        selected_task[0] = username

                                                        # Save changes
                                                        try:
                                                            with open(
                                                                "tasks.txt", "w"
                                                            ) as file:
                                                                for task in tasks:
                                                                    file.write(
                                                                        ", ".join(
                                                                            task
                                                                        ) + "\n"
                                                                    )
                                                            # success message
                                                            print(
                                                                f"Username {username} "
                                                                "was assigned to "
                                                                "the task selecterd."
                                                            )
                                                        except OSError as e:
                                                            print(
                                                                "There was an "
                                                                "error when "
                                                                "writing file:"
                                                                f" {e}"
                                                            )

                                                        # break
                                                        not_found = False
                                                    else:
                                                        print(
                                                            f"Username "
                                                            f"{username} "
                                                            "is not registered"
                                                        )

                                                # get due date
                                                current_date = (
                                                    datetime.date.today()
                                                )

                                                # Get valid due date
                                                while True:
                                                    try:
                                                        date = input(
                                                            "Enter a new "
                                                            "due date "
                                                            "(i.e. 05 Dec 2026): "
                                                        )

                                                        new_due_date = (
                                                            datetime.datetime.strptime(
                                                                date, "%d %b %Y"
                                                            ).date()
                                                        )

                                                        # compare date
                                                        if new_due_date < current_date:
                                                            print(
                                                                "New due date cannot "
                                                                "be previous date."
                                                            )
                                                            continue
                                                        else:
                                                            selected_task[4] = (
                                                                new_due_date.strftime(
                                                                    "%d %b %Y"
                                                                )
                                                            )

                                                            # Save changes
                                                            try:
                                                                with open(
                                                                    "tasks.txt", "w"
                                                                ) as file:
                                                                    for task in tasks:
                                                                        file.write(
                                                                            ", ".join(
                                                                                task
                                                                            ) + "\n"
                                                                        )

                                                                # Success
                                                                # message
                                                                print(
                                                                    "New due date "
                                                                    "was saved "
                                                                    "successfully."
                                                                )
                                                                # break
                                                                not_done = False
                                                                break
                                                            except OSError as e:
                                                                print(
                                                                    "There was"
                                                                    " an error"
                                                                    " when "
                                                                    "writing "
                                                                    f"file: {e}"
                                                                )
                                                    except ValueError:
                                                        print(
                                                            "Invalid date format. "
                                                            "Please use 05 Dec 2026."
                                                        )
                                        # Return to previous menu
                                        elif menu == 4:
                                            break

                                        else:
                                            print(
                                                "Invalid choice. "
                                                "Please try again."
                                            )
                                    except ValueError:
                                        print(
                                            "Error. Text input"
                                            "is not accepted."
                                        )
                        # Return back to task selection
                        elif user_choice == 3:
                            break
                        else:
                            print(
                                "Invalid choice. Please enter choice from menu"
                            )
                    except ValueError:
                        print("Error. Only valid positive number are accepted")

            else:
                print(
                    "\nInvalid input. Please enter the task number "
                )
        except ValueError:
            print("\nError. Please enter a valid number. Not a character.")


# define a function that views completed tasks
def view_completed_task():
    '''
    - Read tasks.txt, check if 'task_completion' is 'yes',
    - if yes, display all completed tasks,otherwise
    - display a relevant message for no tasks completed
    - 'completed_task' tells python whether a completed task has been found or
    not.
    '''

    completed_task = False
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task = line.strip().split(", ")
                task_completion = task[5]

                if task_completion.lower() == "yes":
                    print(f"\n{"-" * 40}")
                    print(f"Task: {task[1]}")
                    print(f"Assigned to: {task[0]}")
                    print(f"Date assigned: {task[3]}")
                    print(f"Due date: {task[4]}")
                    print(f"Task complete? {task[5]}")
                    print(f"Task description: {task[2]}")
                    print("-" * 40)
                    completed_task = True

            if not completed_task:
                print("There are no completed tasks yet.")
    except FileNotFoundError as e:
        print(f"File {e} does not exist.")


# Define a function that help admin to delete a task
def delete_task():
    '''
    - This function helps admin to delete a task by entering its title
    - Load all the task first in a list
    - Get title of the task
    - Check if the title exists from tasks.txt ( list created),
    - if yes, delete it from file,
    - otherwise, display a relevant message
    - to save back the remaining task after deleting a task,
    - Open tasks.txt with 'w' mode to overwrite the whole content of the file
    - 'title_found' help to check whether the title of task is found
   '''
    tasks = []

    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task = line.strip().split(", ")
                tasks.append(task)
    except FileNotFoundError as e:
        print(f"File {e} does not exist.")

    # get the title of the task to delete
    task_title = input("Enter the title of the task you want to delete: ")

    # delete the task if task_title exists
    title_found = False
    for i in range(len(tasks)):
        if task_title.title() == tasks[i][1].title():
            tasks.remove(tasks[i])
            title_found = True
            break

    # Save back the remaining tasks
    if title_found:
        with open("tasks.txt", "w") as file:
            for task in tasks:
                file.write(", ".join(task) + "\n")

        print(f"{task_title} was successfully deleted.")

    # Display relevant message if task was not found
    else:
        print(f"{task_title} does not exist among the existing tasks.")


# Define a function that generates reports
def generate_report():
    '''
    - Read tasks.txt , calculate total number of tasks that have been generated
    total number of completed tasks, total number of uncompleted tasks, total
    number of tasks that haven't been completed and are overdue, the percentage
    of tasks that are incomplete, and percentage tasks that are overdue
    - Create task_overview.txt that contains the above calculated results
    - Read user.txt, calculate the total number of users registered, total
    number of tasks generated and stored to tasks.txt.
    - for each user, describe:
        1. The total number of tasks assigned to that user.
        2. The percentage of the total number of tasks that have
        been assigned to that user
        3. The percentage of the tasks assigned to that user that
        have been completed
        4. The percentage of the tasks assigned to that user that
        must still be completed
        5. The percentage of the tasks assigned to that user that
        have not yet been completed and are overdue
    '''
    # Track whether both reports are generated successfully
    reports_created = True

    # load tasks
    tasks = []
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task = line.strip().split(", ")
                tasks.append(task)
    except FileNotFoundError as e:
        print(f"File {e} was not found.")

    # total tasks generated
    total_tasks_gen = len(tasks)

    # total tasks completed, uncompleted tasks, and total number of tasks that
    # haven't been completed and are overdue, total overdue tasks
    total_completed = 0
    total_uncompleted = 0
    total_incompl_overdue = 0

    # current date
    today = datetime.date.today()
    for task in tasks:
        due_date = datetime.datetime.strptime(task[4], "%d %b %Y").date()
        if task[5].lower() == "yes":
            total_completed += 1
        elif task[5].lower() == "no":
            total_uncompleted += 1

        if due_date < today:

            if task[5].lower() == "no":
                total_incompl_overdue += 1

    # Calculate percentage of incomplete tasks, and percentage of overdue tasks
    if total_tasks_gen > 0:
        perc_incomplete = (total_uncompleted / total_tasks_gen) * 100
        perc_overdue = (total_incompl_overdue / total_tasks_gen) * 100
    # handle zero division
    else:
        perc_incomplete = 0
        perc_overdue = 0

    # Create task_overview.txt
    try:
        with open("task_overview.txt", "w") as file:
            file.write(f"Total tasks generated: {total_tasks_gen}\n")
            file.write(f"Total completed tasks: {total_completed}\n")
            file.write(f"Total uncompleted tasks: {total_uncompleted}\n")
            file.write(f"Total incomplete and overdue tasks: "
                       f"{total_incompl_overdue}\n")
            file.write(f"Percentage of incomplete tasks: "
                       f"{perc_incomplete:.2f}%\n")
            file.write(f"Percentage of overdue tasks: {perc_overdue:.2f}%\n")

    except OSError as e:
        print(f"Error creating task_overview.txt: {e}")

    # Load users
    users = []

    try:
        with open("user.txt", "r") as file:
            for line in file:
                user = line.strip().split(",")
                users.append(user)
    except FileNotFoundError as e:
        print(f"File {e} was not found.")
        reports_created = False

    # Total user registered
    total_regist_user = len(users)

    # Create use_overview.txt
    try:
        with open("user_overview.txt", 'w') as file:
            file.write(f"Total number of tasks tracked: "
                       f"{total_tasks_gen}\n")
            file.write(f"Total registered users: {total_regist_user}\n\n")

            for user in users:
                username = user[0].strip()

                # Initialise counters for this user
                user_total_tasks = 0
                user_completed = 0
                user_uncompleted = 0
                user_overdue = 0

                # Loop through all tasks
                for task in tasks:

                    # Check whether the task belongs to this user
                    if task[0] == username:
                        due_date = datetime.datetime.strptime(
                            task[4], "%d %b %Y"
                        ).date()

                        # total tasks assigned to user
                        user_total_tasks += 1

                        # completed tasks
                        if task[5].lower() == "yes":
                            user_completed += 1
                        elif task[5].lower() == "no":
                            user_uncompleted += 1

                        # overdue tasks
                        if due_date < today:
                            if task[5].lower() == "no":
                                user_overdue += 1

                # Calculate statistics
                if total_tasks_gen > 0 and user_total_tasks > 0:

                    perc_user_tasks = (
                        user_total_tasks / total_tasks_gen
                    ) * 100

                    perc_user_completed = (
                        user_completed / user_total_tasks
                    ) * 100

                    perc_user_incomplete = (
                        user_uncompleted / user_total_tasks
                    ) * 100

                    perc_user_overdue = (user_overdue / user_total_tasks) * 100
                else:
                    perc_user_tasks = 0
                    perc_user_completed = 0
                    perc_user_incomplete = 0
                    perc_user_overdue = 0

                # Write this user's statistics
                file.write(f"Username: {username}\n")
                file.write(f"Total tasks assigned: {user_total_tasks}\n")
                file.write(f"Percentage of all system tasks: "
                           f"{perc_user_tasks:.2f}%\n")
                file.write(f"Percentage of tasks completed: "
                           f"{perc_user_completed:.2f}%\n")
                file.write(f"Percentage of tasks incomplete: "
                           f"{perc_user_incomplete:.2f}%\n")
                file.write(f"Percentage of incomplete and overdue tasks: "
                           f"{perc_user_overdue:.2f}%\n\n")

    except OSError as e:
        print(f"Error creating user_overview.txt: {e}")
        reports_created = False

    # Display success message only if both reports were created
    if reports_created:
        print("\nReports successfully generated!")


# Define a function that displays the statistics
def display_statistics():
    """
    Checks whether the user and task overview reports exist.
    If either report is missing, generates both reports.
    Displays the user overview and task overview statistics
    using their respective nested functions.
    """
    def display_task_overview():
        print("\n========== TASK OVERVIEW ==========")

        with open("task_overview.txt", "r") as file:
            print(file.read())

    def display_user_overview():
        print("\n========== USER OVERVIEW ==========")

        with open("user_overview.txt", "r") as file:
            print(file.read())

    if (not os.path.exists("user_overview.txt")
            or not os.path.exists("task_overview.txt")):
        generate_report()

    display_task_overview()
    display_user_overview()


# Define a main function
def main():
    '''
    - Controls the flow of the program
    - Log in the user, then
    - Check the current user logged in, if it's admin, display admin menu,
    - otherwise, display non-admin menu
    - The user chooses the option
    - The program stops once the user exit
    '''
    # Log in
    log_in()

    # Admin only
    if current_user.lower() == "admin":
        while True:
            # Display menu
            admin_menu()
            option = input("Option: ").strip().lower()

            # Register user
            if option == "r":
                register_user()

            # Add a task
            elif option == "a":
                add_task()

            # View all tasks
            elif option == "va":
                view_all_tasks()

            # View my task
            elif option == "vm":
                view_my_task()

            # View completed tasks
            elif option == "vc":
                view_completed_task()

            # Delete tasks
            elif option == "del":
                delete_task()

            # display statistics
            elif option == "ds":
                display_statistics()

            #  generate reports
            elif option == "gr":
                generate_report()
            # Exit
            elif option == "e":
                print("Goodbye!!")
                exit()

            # Invalid choice
            else:
                print("Invalid option. Please try again.")

    # Non-admin users
    else:
        while True:
            # Display menu
            non_admin_menu()
            option = input("Option: ").strip().lower()

            # Add task
            if option == "a":
                add_task()

            # View all tasks
            elif option == "va":
                view_all_tasks()

            # View my task
            elif option == "vm":
                view_my_task()

            # Exit
            elif option == "e":
                print("Goodbye!!")
                exit()

            # Invalid option
            else:
                print("Invalid option. Please try again.")


main()
