import shutil
from pathlib import Path
from src.plan_writer.input_handler import *
from src.plan_writer.file_handler import init_file, file_writer
from src.plan_writer.formatter import mode_to_markdown

mode_list = []

day_number = int(input("Enter the day number: "))
md_file = init_file(day_number)

ready_to_format = False
auto_add_reflection = False

while not ready_to_format:

    mode = choose_mode(mode_list)

    subject = choose_subject(mode.get_subject_list())

    show_tasks(subject.get_task_list())

    if input("Review plan? (y/n): ").lower() == "y":

        for mode in mode_list:
            try:
                print(mode_to_markdown(mode))
            except AttributeError("Subject list is empty"):
                print(f"{mode.mode_name} has no subjects")
        if input("Auto add reflection tasks? (y/n): ").lower() == "y":
            auto_add_reflection = True

        if input("Create File? (y/n): ").lower() == "y":
            ready_to_format = True
        else:
            continue

markdown_text = ""
for mode in mode_list:
    markdown_text += mode_to_markdown(mode)

file_writer(md_file, markdown_text, auto_add_reflection)

source = Path(md_file.file_name)
destination = "/home/raphael/Documents/Work/Planning/DayPlans/" + md_file.file_name

shutil.move(source, destination)





