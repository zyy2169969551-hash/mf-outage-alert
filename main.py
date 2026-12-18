import os

LINE = "Friday Deploy Again (we swore an oath, framed it, and broke it before lunch)"

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
