from os import system
from time import sleep
from copy import deepcopy
from typing import Tuple

class Square: # square class
    grid = (0,0)
    isAlive = False

    def __init__(self, _row, _column, _isAlive = False):
        self.row = _row
        self.column = _column
        self.isAlive = _isAlive

    def setAlive(self, _isAlive):
        self.isAlive = _isAlive

def clear(): # cmd console clear
    system('cls')

def render(): # render (clears cmd and draws boxes)
    clear()
    for row in range(rows):
        _str = ""
        for col in range(columns):
            if squareDict_PreFrame[(row, col)].isAlive:
                _str += "[■]"
            else:
                _str += "[ ]"
        print(_str)

def wrap(num): # wraparound the edges of the grid
    if num < 0:
        return num + rows
    elif num > (rows - 1):
        return num - rows
    else:
        return num

def toggle(b): # toggle true/false
    if b:
        return False
    else:
        return True

def checkNeighbors(coordinate, isAlive): # checks if neighbors are alive
    neighborsAlive = 0
    if squareDict_PreFrame[(wrap(coordinate[0] + 1), wrap(coordinate[1] + 1))].isAlive:
        neighborsAlive += 1
    if squareDict_PreFrame[(wrap(coordinate[0] + 1), wrap(coordinate[1]))].isAlive:
        neighborsAlive += 1
    if squareDict_PreFrame[(wrap(coordinate[0] + 1), wrap(coordinate[1] - 1))].isAlive:
        neighborsAlive += 1
    if squareDict_PreFrame[(wrap(coordinate[0]), wrap(coordinate[1] + 1))].isAlive:
        neighborsAlive += 1
    if squareDict_PreFrame[(wrap(coordinate[0]), wrap(coordinate[1] - 1))].isAlive:
        neighborsAlive += 1
    if squareDict_PreFrame[(wrap(coordinate[0] - 1), wrap(coordinate[1] + 1))].isAlive:
        neighborsAlive += 1
    if squareDict_PreFrame[(wrap(coordinate[0] - 1), wrap(coordinate[1]))].isAlive:
        neighborsAlive += 1
    if squareDict_PreFrame[(wrap(coordinate[0] - 1), wrap(coordinate[1] - 1))].isAlive:
        neighborsAlive += 1
    if neighborsAlive >= 4 or neighborsAlive <= 1 or (neighborsAlive == 2 and not isAlive):
        return False
    else:
        return True

# setup

rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))
sleepTime = float(input("Enter sleep time (in seconds): "))
clear()

squareDict_PreFrame = {} # pre-render square dictionary (to reference for neighbors)
squareDict_PostFrame = {} # post-render square dictionary (to apply the to pre-frame for the next frame)

for r in range(rows): # define the grid
    for c in range(columns):
        squareDict_PreFrame[(r, c)] = Square(r, c, False)

squareDict_PostFrame = deepcopy(squareDict_PreFrame)
render()

# execute code

while True:
    print("-------------------")
    print(f"these values begin at top-left and move right and downwards respectively.\nRows Inputted: {rows}\nColumns Inputted: {columns}\nSleep Time: {sleepTime}")
    x = int(input(f"Enter x coordinate to toggle (Range 1-{rows}): "))
    y = int(input(f"Enter y coordinate to toggle (Range 1-{columns}): "))
    squareDict_PreFrame[(x - 1, y - 1)].setAlive(toggle(squareDict_PreFrame[(x - 1, y - 1)].isAlive))

    render()

    _input = input("start simulation? (Y/N) ")
    if _input is not "N":
        break

while True:
    render()

    for r in range(rows):
        for c in range(columns):
            squareDict_PostFrame[(r, c)].setAlive(checkNeighbors((r, c), squareDict_PreFrame[(r, c)].isAlive))

    sleep(sleepTime)
    squareDict_PreFrame = deepcopy(squareDict_PostFrame)