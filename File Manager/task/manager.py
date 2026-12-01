import os
import pathlib
import shutil
from pathlib import Path

root_dir_path = os.path.join('module', 'root_folder')
if os.path.isdir(root_dir_path):
    os.chdir(root_dir_path)
ROOT = Path(os.getcwd()).resolve()


def resolve(path):
    """Absolut path : relative to the cwd, or absolute as such."""
    p = Path(path)
    if not p.is_absolute():
        p = Path(os.getcwd()) / p
    return p


def print_current_path():
    print(os.getcwd())


def move_up():
    target = Path(os.getcwd()).parent.resolve()
    if target == ROOT or ROOT in target.parents:
        os.chdir(target)
        print(target.name)
    else:
        print('No such file or directory')


def go_to(s):
    p = resolve(s)
    if p.is_dir():
        os.chdir(p)
        print(p.name)          # dir's name, not the full path
    else:
        print('No such file or directory')


def subdirectories_list(directory=None, option=None):
    cwd = Path(directory) if directory else Path(os.getcwd())
    dir_list, file_list = [], []
    for f in os.listdir(cwd):
        (dir_list if (cwd / f).is_dir() else file_list).append(f)
    for name in sorted(dir_list):
        print(name)
    for name in sorted(file_list):
        full = cwd / name
        if option is None:
            print(name)
        elif option == 'l':
            print(f"{name} {os.stat(full).st_size}")
        else:
            size = os.stat(full).st_size
            if size >= 1024 ** 3:
                print(f"{name} {size // 1024 ** 3}GB")
            elif size >= 1024 ** 2:
                print(f"{name} {size // 1024 ** 2}MB")
            elif size >= 1024:
                print(f"{name} {size // 1024}KB")
            else:
                print(f"{name} {size}B")


def delete_file_or_dir(param):
    path = resolve(param)
    if path.is_dir():
        shutil.rmtree(path)
    elif path.is_file():
        path.unlink()
    else:
        print('No such file or directory')


def target_path(src_path, dest_str):
    """Final target : in the 'dest' folder if it is a folder, otherwise 'dest' itself."""
    dest_path = resolve(dest_str)
    if dest_path.is_dir():
        return dest_path / src_path.name
    return dest_path


def move_file(src, dest):
    src_path = resolve(src)
    if not src_path.exists():
        print('No such file or directory')
        return
    target = target_path(src_path, dest)
    if target.exists():
        print('The file or directory already exists')
    elif not target.parent.is_dir():
        print('No such file or directory')
    else:
        shutil.move(str(src_path), str(target))


def copy_file(src, dest):
    src_path = resolve(src)
    if not src_path.is_file():
        print('No such file or directory')
        return
    target = target_path(src_path, dest)
    if not target.parent.is_dir():
        print('No such file or directory')
    elif target.exists():
        print(f'{src_path.name} already exists in this directory')
    else:
        shutil.copy(str(src_path), str(target))




def make_directory(param):
    path = resolve(param)
    if path.exists():
        print('The directory already exists')
    else:
        os.mkdir(path)





def move_files_by_extension(extension, dest):
    files = Path.cwd().iterdir()
    files = [f for f in files if f.is_file() and f.suffix == extension]

    if not files:
        print(f'File extension {extension} not found in this directory')
    else:
        for f in files:
            while True:
                move_file2(f, dest)
                break


def move_file2(src, dest):
    src_path = resolve(src)
    target = target_path(src_path, dest)

    if target.exists():
        while True:
            to_replace = input(f'{target.name} already exists in this directory. Replace? (y/n)')
            if to_replace == 'y':
                shutil.move(str(src_path), str(target))
                break
            elif to_replace == 'n':
                break
    else:
        shutil.move(str(src_path), str(target))




def copy_files_by_extension(extension, dest):
    files = Path.cwd().iterdir()
    files = [f for f in files if f.is_file() and f.suffix == extension]

    if not files:
        print(f'File extension {extension} not found in this directory')
    else:
        for f in files:
            while True:
                copy_file2(f, dest)
                break


def delete_by_extension(extension):
    files = Path.cwd().iterdir()
    files = [f for f in files if f.is_file() and f.suffix == extension]

    if not files:
        print(f'File extension {extension} not found in this directory')
    else:
        for f in files:
            f.unlink()



def copy_file2(src, dest):
    src_path = resolve(src)
    target = target_path(src_path, dest)

    if target.exists():
        while True:
            to_replace = input(f'{target.name} already exists in this directory. Replace? (y/n)')
            if to_replace == 'y':
                shutil.copy(str(src_path), str(target))
                break
            elif to_replace == 'n':
                break
    else:
        shutil.copy(str(src_path), str(target))




###
print("Input the command")


while True:
    command = input()
    command_list = command.split()

    if command == "pwd":
        print_current_path()

    elif command.startswith("ls"):
        if command == "ls -lh":
            subdirectories_list(option='lh')
        elif command == "ls -l":
            subdirectories_list(option='l')
        elif command == "ls":
            subdirectories_list()
        else:
            subdirectories_list(command_list[1])

    elif command.startswith("cd"):
        if command == "cd ..":
            move_up()
        elif command == "cd":
            print('Invalid command')
        else:
            go_to(command[3:].strip())

    elif command.startswith("rm"):
        if command == "rm":
            print('Specify the file or directory')
        elif command[3:].strip().startswith("."):
            delete_by_extension(command[3:].strip())
        else:    
            delete_file_or_dir(command[3:].strip())

    elif command.startswith("mv"):
        if len(command_list) != 3:
            print('Specify the current name of the file or directory and the new location and/or name')
        elif command_list[1].startswith("."):
            move_files_by_extension(command_list[1], command_list[2])
        else:
            move_file(command_list[1], command_list[2])

    elif command.startswith("mkdir"):
        if command == "mkdir":
            print('Specify the name of the directory to be made')
        else:
            make_directory(command[6:].strip())

    elif command.startswith("cp"):
        if len(command_list) < 2:
            print('Specify the file')
        elif len(command_list) != 3:
            print('Specify the current name of the file or directory and the new location and/or name')
        elif command_list[1].startswith("."):
            copy_files_by_extension(command_list[1], command_list[2])
        else:
            copy_file(command_list[1], command_list[2])

    elif command.strip() == 'quit':
        exit()
    else:
        print('Invalid command')