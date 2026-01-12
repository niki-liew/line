import os
import time
import keyboard

sx = 150
sy = 45

px = 0
py = 0

char = 'N'
blank = '.'

m = 2
c = 0
t = 0

rotMode = 0
posMode = 0
transposMode = 0

funcType = 1

def cls():
    os.system("cls")

def drawScreen(px, py, sx, sy, m, c, t, char, blank, funcType):
    func = None
    while True:
        if funcType == 1:
            func = m*(px + t) + c
        if funcType == 2:
            func = (px + t)*(px + t) + c
        if funcType == 3:
            func = (px + t)*(px + t)*(px + t) + c

        if px < sx:
            if func == py:
                print(char, end='')
            else:
                print(blank, end='')
            px += 1
        if px >= sx:
            if func == py:
                print(char)
            else:
                print(blank)
            px = 0
            py += 1
        if py > sy:
            break

    if funcType == 1:
            print('y = m(x + t) + c')
    if funcType == 2:
        print('y = (x + t)^2 + c')
    if funcType == 3:
        print('y = (x + t)^3 + c')

    print('m = '+str(m))
    print('c = '+str(c))
    print('t = '+str(t))

def keypress():
    if keyboard.is_pressed('1'):
        return 1
    elif keyboard.is_pressed('2'):
        return 2
    elif keyboard.is_pressed('3'):
        return 3
    else:
        return 1

keyboard.press('f11')

while True:
    cls()
    funcType = keypress()
    drawScreen(px, py, sx, sy, m, c, t, char, blank, funcType)

    if rotMode == 0:
        m += 1
    else:
        m -= 1
    if m > 10:
        rotMode = 1
    if m < -10:
        rotMode = 0

    if posMode == 0:
        c += 1
    else:
        c -= 1
    if c > sy:
        posMode = 1
    if c < 0:
        posMode = 0

    if transposMode == 0:
        t -= 1
    else:
        t += 1
    if t < -sx:
        transposMode = 1
    if t > 0:
        transposMode = 0

    time.sleep(0.05)