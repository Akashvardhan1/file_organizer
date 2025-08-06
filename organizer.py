import os
import shutil

def organize_files(folder_path):
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            ext = file.split('.')[-1].lower()

            if ext in ['jpg', 'jpeg', 'png']:
                move_to = os.path.join(folder_path, 'Images')
            elif ext == 'pdf':
                move_to = os.path.join(folder_path, 'PDFs')
            elif ext in ['mp4', 'mov']:
                move_to = os.path.join(folder_path, 'Videos')
            elif ext in ['doc', 'docx']:
                move_to = os.path.join(folder_path, 'Docs')
            else:
                move_to = os.path.join(folder_path, 'Others')

            os.makedirs(move_to, exist_ok=True)
            shutil.move(file_path, os.path.join(move_to, file))

    print(" Files Organized!")

# 👉 Replace this path with the one you want to organize
organize_files(r"C:\Users\akash\OneDrive\Desktop\PROJECTS\file_organizer\testfolder")

