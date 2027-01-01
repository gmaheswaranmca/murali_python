import random
HEIGHTS=[10,20,30,40,50]
BEG=random.randint(0,2)
END=random.randint(2,4)
for x in range (BEG,END):
    print(HEIGHTS[x],end="@")