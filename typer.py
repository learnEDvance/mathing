from pynput import keyboard

seq=''
totype=[]
i=0
while True:
    totype=list(str(i))
    typed=0
    while typed<len(totype):
        if keyboard.Key.char==totype[typed]:
                print('/r'.join(totype[0:typed],'_',end=''))
                typed+=1
    print()
    i+=1