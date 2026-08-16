from mdutils import MdUtils

global_day_number = 0

def init_file(day_number: int) -> MdUtils:
    global global_day_number
    global_day_number = day_number
    day_name = day_name_from_number(global_day_number)
    file_name = f"Day{day_number}Plan.md"
    title = f"{day_name} (Day {day_number})"
    mdFile = MdUtils(file_name=file_name, title=title)
    mdFile.new_line("---\n\n")
    return mdFile


def day_name_from_number(day_number: int) -> str:
    global global_day_number
    day_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_name = day_list[(day_number + 1) % 7]
    return day_name


def file_writer(mdFile: MdUtils, content: str, auto_add_reflection: bool):
    global global_day_number
    mdFile.write(content)
    reflection_mode = """
    
## Reflection

> * [ ] Journal
> * [ ] Plan """ + day_name_from_number(global_day_number + 1)
    if auto_add_reflection:
        mdFile.write(reflection_mode)
    mdFile.create_md_file()

# file = init_file(3)
# file_writer(file, "> ### Python\n>\n> * [ ] Continue with something", True)
