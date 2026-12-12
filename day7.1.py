with open("day7input.txt", "r") as file:
    text = file.readlines()

variables:dict[str,tuple[int,int]] = {"CNBDV":(0,0), "TFGFFR":(1,1), "DVDPHV":(2,2)}

def search(s:str):
    split = s.strip().split()
    if split[0] not in variables:
        if split[2] == "at":
            variables[split[0]] = (int(split[3].split(",")[0]),int(split[3].split(",")[1]))
        elif split[2] == "between":
            if split[3] not in variables:
                for line in text:
                    if line.split()[0] == split[3]:
                        search(line)
                        break
            if split[5] not in variables:
                for line in text:
                    if line.split()[0] == split[5]:
                        search(line)
                        break
            variables[split[0]] = (int((variables[split[3]][0] + variables[split[5]][0])/2),int((variables[split[3]][1] + variables[split[5]][1])/2))
        else:
            if split[4] not in variables:
                for line in text:
                    if line.split()[0] == split[4]:
                        search(line)
                        break
            offset = split[2].split(",")
            variables[split[0]] = (variables[split[4]][0] + int(offset[0]), variables[split[4]][1] + int(offset[1]))



for line in text:
    search(line)
print(variables["SHOVEL"])
