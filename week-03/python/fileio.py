# write and read a file
with open("notes.txt", "w") as f:
    f.write("line one\nline two\n")

with open("notes.txt") as f:
    for line in f:
        print(line.strip())

# error handling
try:
    with open("missing.txt") as f:
        print(f.read())
except FileNotFoundError as e:
    print("Error handled:", e)
finally:
    print("Done")
