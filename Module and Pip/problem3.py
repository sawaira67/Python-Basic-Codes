import os
directory_path="/Program Files"
contents=os.listdir(directory_path)
for items in contents:
    print(items)