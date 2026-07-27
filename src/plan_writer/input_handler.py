from models import Mode, Subject


def create_mode(mode_list: list[Mode], mode_name:str = "") -> list[Mode]:
    while not mode_name:
        mode_name = input("Enter Mode name: ")
    mode = Mode(mode_name)
    mode_list.append(mode)
    return mode_list


def remove_mode(mode_list: list[Mode]) -> None:
    for i, mode in enumerate(mode_list):
        print(f"{i}. {mode.mode_name}")
    mode_choice = int(input("remove mode: "))
    mode_list.remove(mode_list[mode_choice])


def create_subject(subject_list: list[Subject], subject_name:str = "") -> list[Subject]:
    while not subject_name:
        subject_name = input("enter the subject: ")
    subject = Subject(subject_name)
    subject_list.append(subject)
    return subject_list


def remove_subject(subject_list: list[Subject]) -> None:
    for i, subject in enumerate(subject_list):
        print(f"{i}. {subject.subject_name}")
    subject_choice = int(input("choose subject: "))
    subject_list.remove(subject_list[subject_choice])


def create_task(task_list: list[str]) -> list[str]:
    task_list.append(input("enter the task: "))
    return task_list


def remove_task(task_list: list[str]) -> None:
    for i, task in enumerate(task_list):
        print(f"{i}. {task}")
    task_choice = int(input("remove task: "))
    task_list.remove(task_list[task_choice])


def choose_mode(mode_list: list[Mode]) -> Mode:
    while True:
        for i, mode in enumerate(mode_list):
            print(f"{i}. {mode.mode_name}")

        print(f"{len(mode_list)}. Create Mode")
        if mode_list:
            print(f"{len(mode_list) + 1}. Delete Mode")
        try:
            mode_choice = int(input("choose mode: "))
            if mode_choice == len(mode_list):
                mode_list = create_mode(mode_list)

            elif mode_choice == len(mode_list) + 1:
                if mode_list:
                    remove_mode(mode_list)
                else:
                    print("invalid choice")
            elif 0 <= mode_choice < len(mode_list):
                print(f"You have chosen {mode_list[mode_choice].mode_name}")
                return mode_list[mode_choice]
            else:
                print("invalid choice")

        except ValueError:
            print("invalid choice")




def choose_subject(subject_list: list[Subject]) -> Subject:
    while True:
        for i, subject in enumerate(subject_list):
            print(f"{i}. {subject.subject_name}")

        print(f"{len(subject_list)}. Create Subject")
        if subject_list:
            print(f"{len(subject_list) + 1}. Delete Subject")
        try:
            subject_choice = int(input("choose subject: "))
            if subject_choice == len(subject_list):
                subject_list = create_subject(subject_list)
            elif subject_choice == len(subject_list) + 1:
                if subject_list:
                    remove_subject(subject_list)
                else:
                    print("invalid choice")
            elif 0 <= subject_choice < len(subject_list):
                print(f"You have chosen {subject_list[subject_choice].subject_name}")
                return subject_list[subject_choice]

            else:
                print("invalid choice")
        except ValueError:
            print("invalid choice")


def show_tasks(task_list: list[str]) -> None:
    while True:
        print(f"{len(task_list)} Tasks:")
        for i, task in enumerate(task_list):
            print(f"{i}. {task}")

        add_task = input("add task(Y/n): ")
        if add_task == "Y" or add_task == "y":
            task_list = create_task(task_list)
        elif add_task == "N" or add_task == "n":
            rmv_task = input("remove task(Y/n): ")
            if rmv_task == "Y" or rmv_task == "y":
                remove_task(task_list)
            elif rmv_task == "N" or rmv_task == "n":
                break
            else:
                print("invalid choice")
        else:
            print("invalid choice")

# Testing Program
# Computer_Mode = Mode("Computer Mode")
# Theory_Mode = Mode("Theory Mode")
# test_list = [Computer_Mode, Theory_Mode]
# temp = choose_mode(test_list)
# print(f"You have selected: {temp.mode_name}")
