from random import *
from itertools import product
text = "[9] [3] [0->4] [/3] [*6] [bksp] [*9] [oct] [1->9]"
beispiel = "[9] [*9] [/2] [1->9] [oct] [bksp]"

text = text.split()

numbers = 1
display = 0
allinstructions = []

def A(display, zahl):
    if display != 0:
        display = str(display)
        display += str(zahl)
    else:
        display = zahl
    return int(display)

def B(display, zahl):
    display = display * zahl
    return display

def C(display, zahl):
    display = int(float(display)) // zahl
    return display

def D(display, zahl1, zahl2):
    display = str(display)
    display = display.replace(zahl1, zahl2)
    return int(display)

def E(display):
    display = int(oct(display)[2:])
    return int(display)

def F(display):
    if len(str(display)) > 1:
        display = str(display)[:-1]
    else:
        display = 0
    return int(float(display))


print(text)

for instruction in text:

    instruction = instruction[1:-1]
    
    if instruction.isdigit():
        allinstructions.append(["A", instruction])
    
    elif instruction[0].startswith("*"):
        allinstructions.append(["B", int(instruction[1:])])
    
    elif instruction[0].startswith("/"):
        allinstructions.append(["C", int(instruction[1:])])
    
    elif "->" in instruction:
        allinstructions.append(["D"] + instruction.split("->"))
    
    elif instruction[0] == "o":
        allinstructions.append(["E"])
    
    elif instruction[0] == "b":
        allinstructions.append(["F"])

print(allinstructions)

zahlen = []
zahlen.append("0")
ergebnis = 0

a  = 0
for buttons in product(allinstructions, repeat = 3):

    a += 1

    for i, instruction in enumerate(buttons):
        
        if instruction[0] == "A":
            display = A(display, int(buttons[i][1]))
        
        elif instruction[0] == "B":
                    display = B(display, int(buttons[i][1]))
        
        elif instruction[0] == "B":
                    display = B(display, int(buttons[i][1]))
        
        elif instruction[0] == "C":
                    display = C(display, int(buttons[i][1]))
        
        elif instruction[0] == "D":
                    display = D(display, buttons[i][1], buttons[i][2])
        
        elif instruction[0] == "E":
                    display = E(display)
        
        elif instruction[0] == "F":
                    display = F(display)

        if display not in zahlen:
            zahlen.append(display)
    
    display = 0
    
    



for zahl in zahlen:
    ergebnis = int(zahl) + int(ergebnis)
print("Ergebnis Teil 1: " + str(ergebnis))

# Teil 2


zahlen = {0}
approve = [0]

while approve:
    temp = approve.pop(0)

    for instruction in allinstructions:
        if instruction[0] == "A":
            new = A(temp, int(instruction[1]))
        elif instruction[0] == "B":
            new = B(temp, int(instruction[1]))
        elif instruction[0] == "C":
            new = C(temp, int(instruction[1]))
        elif instruction[0] == "D":
            new = D(temp, instruction[1], instruction[2])
        elif instruction[0] == "E":
            new = E(temp)
        elif instruction[0] == "F":
            new = F(temp)
        
        if new <= 9999 and new not in zahlen:
            zahlen.add(new)
            approve.append(new)

print("Ergebnis Teil 2: " + str(sum(zahlen)))