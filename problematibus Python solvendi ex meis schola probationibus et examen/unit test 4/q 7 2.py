#predict the output 
l = [12,35,45,36,78]
for i in l:
    if i%3==0:
        print(i+3,end='@')
    else:
        print(i,end="$")