import os 
import shutil

source_folder = "test_folder"

for file in os.listdir(source_folder):
    print(file)

    file_path = os.path.join(source_folder,file)   

    if os.path.isfile(file_path):
        extension = file.split(".")[-1]  #output e.g = jpg
        #name, extension = os.path.splitext(file)  # output e.g = .jpg
        print(file, "->", extension)

folders = {
    "Images" : ["jpg", "jpeg", "png"],
    "Documents" : ["pdf", "docx", "txt"],
}  

for folder in folders:
    folder_path = os.path.join(source_folder, folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)


for file in os.listdir(source_folder):
    file_path= os.path.join(source_folder,file)

    if os.path.isfile(file_path):
        extension = file.split(".")[-1]

        for folder, extensions in folders.items():
            if extension in extensions:
                destination = os.path.join(source_folder,folder, file)
                shutil.move(file_path, destination)
            

