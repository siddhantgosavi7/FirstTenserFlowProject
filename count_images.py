import os

dataset_path = "Dataset/train"
dataset_path1="Dataset/test"
dataset_path2="Dataset/val"
print("\nImage Count Per Class:\n")

for folder in os.listdir(dataset_path):
    folder_path = os.path.join(dataset_path, folder)

    if os.path.isdir(folder_path):
        count = len(os.listdir(folder_path))
        print(f"{folder}: {count} images")
        
for folder in os.listdir(dataset_path1):
    folder_path = os.path.join(dataset_path1, folder)

    if os.path.isdir(folder_path):
        count = len(os.listdir(folder_path))
        print(f"{folder}: {count} images")
        
for folder in os.listdir(dataset_path2):
    folder_path = os.path.join(dataset_path2, folder)

    if os.path.isdir(folder_path):
        count = len(os.listdir(folder_path))
        print(f"{folder}: {count} images")