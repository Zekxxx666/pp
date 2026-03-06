text = open("text.txt", encoding= "utf-8")

data = text.read()

print(data)

count_a = 0 

for item in data:
    if item == "а":
        count_a += 1

file_out = open("result.txt", "w")

procent_a = count_a / len(data) * 100
procent_a_str = f"{procent_a:.2f}"

file_out.write(procent_a_str)

text.close()
file_out.close()