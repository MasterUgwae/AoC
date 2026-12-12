with open("day8input.txt", "r") as file:
    text = file.readlines()
seed = text[0].strip().split()[-1]
start = int(text[1].strip().split()[-1])+100000000
length = int(text[2].strip().split()[-1])
N=1
while len(seed) < start+length:
    extracted = seed[N-1:N-1+N]
    seed = seed + extracted[::-1]
    N+=1
for i in range(length,len(seed)):
    if seed[i-length:i] == seed[start:start+length]:
        print(i)
print(len(seed[start-1:start-1+length]))
