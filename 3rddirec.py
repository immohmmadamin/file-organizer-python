import os
import shutil

source_folder = "videos"

file_types = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"]
}

for folder in file_types:
    os.makedirs(os.path.join(source_folder,folder), exist_ok= True)
    os.makedirs(os.path.join(source_folder, "others "), exist_ok= True)
for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder,file)
    if os.path.isfile(source_folder):
        move = False
    for folder , extentions in file_types.items():
        if folder.lower().endswith(tuple(extentions)):
            shutil.move(os.path.join(source_folder,folder,file))
            move = True
            if not move:
                shutil.move(os.path.join(source_folder,"others", file))
    print("File organised Succesfully")