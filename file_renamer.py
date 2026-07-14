import os
import time

# Color codes for terminal
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def show_banner():
    print(BLUE + "=" * 55)
    print("        FILE RENAMING AUTOMATION SYSTEM")
    print("=" * 55 + RESET)
    print()


def rename_files(folder_path, prefix):

    if not os.path.exists(folder_path):
        print("Folder not found!")
        return

    files = os.listdir(folder_path)

    file_count = 1
    renamed_files = []

    print(YELLOW + "\nFiles Found:" + RESET)

    for file in files:
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            print("📄", file)


    print("\nStarting Renaming Process...\n")
    time.sleep(1)


    for file in files:

        old_path = os.path.join(folder_path, file)

        if os.path.isfile(old_path):

            extension = os.path.splitext(file)[1]

            new_name = f"{prefix}_{file_count}{extension}"

            new_path = os.path.join(folder_path, new_name)


            os.rename(old_path, new_path)


            renamed_files.append(
                {
                    "Old Name": file,
                    "New Name": new_name
                }
            )

            print(
                GREEN +
                f"✔ {file}  --->  {new_name}"
                + RESET
            )

            file_count += 1


    print("\n" + BLUE + "="*55)
    print("RENAMING COMPLETED SUCCESSFULLY")
    print("="*55 + RESET)


    print("\nRenaming Report:")
    
    for item in renamed_files:
        print(
            f"{item['Old Name']}  →  {item['New Name']}"
        )



# Main Program

show_banner()


folder = input(
    "Enter folder name (Example: Sample_Files): "
)

pattern = input(
    "Enter naming pattern (Example: file): "
)


rename_files(folder, pattern)