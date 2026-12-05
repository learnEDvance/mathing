import msvcrt

seq=''
totype=[]
i=0
print("Type here->")
while True:
    totype=str(i)
    typed=0
    while typed<len(totype):
        pressed=msvcrt.getch().decode()
        if pressed==totype[typed]:
                typed+=1
                print('\r'+(totype[0:typed])+'_'*(len(totype)-typed),end='')
    print()
    i+=1