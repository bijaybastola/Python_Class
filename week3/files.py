# data = open("junk.txt")
# lines = data.readlines()

# for line in lines[0:2]:
#     print(line[0:-1])

# data.close

# infile = open("mean_temprature.txt", "r")

# mean_temps = []
# for line in infile:
#     data = line.split()
#     mean_temp = float(data[3])
#     mean_temps.append(mean_temp)
# print(max(mean_temps))
# infile.close()    


# def process_data_line(line):
#     fields = line.strip().split(",")
#     date = fields[1]
#     month = int(date[4:6])
#     day = int(date[6:8])
#     sunshine = float(fields[3])
#     print(month, day, sunshine)

# with open("christchurch_sunshine.csv", encoding="utf-8") as file:
#     line = file.readline()
#     while line and line.strip():
#         line = file.readline()
#     file.readline()
#     file.readline()
#     for line in file:
#         if not line.strip():
#             break
#         process_data_line(line)

# lines= ["first line", "second line", "third line"]
# with open("without_newlines.txt", "w", encoding="utf-8") as file:
#     file.writelines(lines)

# lines= ["first line\n", "second line\n", "third line\n"]
# with open("without_newlines.txt", "w", encoding="utf-8") as file:
#     file.writelines(lines)

 
with open("sunshine_output.csv", "w", encoding="utf-8") as output:
    output.write("month,day,sunshine_hours\n")
    lines= ["Christchurch Aero","20100101","2259","9.9"]  
    for line in lines[0:-1]:
        if line.strip() == "":
            break
        fields = line.strip().split(",")
        date = fields[1]
        month = int(date[4:6])
        day = int(date[6:8])
        sunshine = float(fields[3])
        output.write(f"{month}, {day}, {sunshine:.3f}\n")