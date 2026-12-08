# names = ["ana", "ben", "harry"]
# names.append("mia")
# for name in names:
#     print(f"Hi {name}!")

with open("demo_file.txt", encoding="utf-8-sig") as source:
    lines = source.readlines()
for line in lines[:5]:
    print(line.strip())
  