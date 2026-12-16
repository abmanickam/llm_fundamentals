lines=[]
with open("job.txt", "r") as file:
    lines = file.readlines()
count=0
for line in lines:
    if line.startswith("Must have:") or line.startswith("Nice to have:"):
        count+=len(line.split(","))

print("Total number of skills:", count)