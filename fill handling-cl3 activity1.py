print("=== Science Notes ===")
with open("science-notes.txt", "r") as f:
    for line in f:
        print(line.strip())
print()

print("=== Word Count ===")
with open("maths-notes.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())
print()        

import os
print("=== Mering Notes ===")
if os.path.exists("all-notes.txt"):
    print("all-notes.txt already exists - overwrting")
else:
    print("all-notes.txt not found - creating now")

content = ""
with open("science-notes.txt", "r") as f:
    content += "--- science-notes.txt ---\n"
    content += f.read() + "\n"
with open("maths-notes.txt","r") as f:
    content += "--- maths-notes.txt ---\n"
    content += f.read() + "\n"
with open("all-notes.txt", "w") as out:
    out.write(content)
print("saved to all-notes.txt")
print()        

if os.path.exists("all-notes.txt"):
    os.remove("maths-notes.txt")
    print("maths-notes.txt deleted.")
else:
    print("maths-notes.txt does not exist.")    