
import os

def find_files(folder):
    found = []

    for name in os.listdir(folder):
        path = os.path.join(folder, name)

        if os.path.isfile(path):
            if path.endswith((".java", ".cpp")):
                found.append(path)
        else:
            found.extend(find_files(path))

    return found


for file in find_files("."):
    print(file)