import random
from TP_Helpers import *
import random
### classes ############################################################

class Player:
    def __init__(self):
        self.cx = 400
        self.cy = 400
        self.radius = 10
        self.speedx = 5
        self.speedy = 5
        self.health = 100
        self.spotlightSize = 150
        self.stamina = 100
        self.recovering = False
        self.running = False
        self.minimalStamina = 50
        self.minimalSpotlight = 100
        self.dashDistance = 10
        self.maxHealth = 100
        self.maxStamina = 100
        self.sightRange = 400
        self.angle = 0
        self.bulletSpeed = 40
        self.bulletCount = 10
        self.bullets = [(None, None)] * self.bulletCount
        self.bulletAngle = []
        self.direction = None
        self.dash = False
        self.dashOnCooldown = False

class Room:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    
    def makeRoom(self, map, openDirection): # create room with three walls and one open side
        if openDirection == 'right':
            return [(self.x, self.y - self.height / 2, self.width + 30, 30), (self.x, self.y + self.height / 2, self.width + 30, 30), (self.x - self.width / 2, self.y, 30, self.height + 30)]
        elif openDirection == 'left':
            return [(self.x, self.y - self.height / 2, self.width + 30, 30), (self.x, self.y + self.height / 2, self.width + 30, 30), (self.x + self.width / 2, self.y, 30, self.height + 30)]
        
    def selectRoom(self, mapList): # randomly select room design and move it to random room location
        roomMap = []
        index = random.randint(0, len(mapList) - 1)
        walls = mapList[index]
        for wall in walls:
            if isinstance(wall, Enemy):
                app.enemyList.append(Enemy(wall.cx + self.x, wall.cy + self.y, wall.radius))
            else: 
                roomMap.append((wall[0] + self.x, wall[1] + self.y, wall[2], wall[3]))
        mapList.pop(index)
        return roomMap

    
class Enemy:
    def __init__(self, cx, cy, radius):
        self.cx = cx
        self.cy = cy
        self.radius = radius
        self.speed = 5
        self.angle = 0
        self.health = 100
        self.sightRange = 100
        self.playerFound = False

    def findPath(self, app):
        grid, targetRow, targetCol, startRow, startCol = self.makeBFSGrid(app)
        if grid[targetRow][targetCol] == None: # if no solution terminate
            return
        moveList = []
        rows, cols = len(grid), len(grid[0])
        while startRow != targetRow or startCol != targetCol:
            if grid[targetRow][targetCol] == -1:
                break
            if targetRow - 1 >= 0 and grid[targetRow - 1][targetCol] == grid[targetRow][targetCol] - 1 and grid[targetRow - 1][targetCol] != -1:
                moveList.append((targetRow - 1, targetCol))
                targetRow -= 1
            elif targetRow + 1 < rows and grid[targetRow + 1][targetCol] == grid[targetRow][targetCol] - 1 and grid[targetRow + 1][targetCol] != -1:
                moveList.append((targetRow + 1, targetCol))
                targetRow += 1
            elif targetCol - 1 >= 0 and grid[targetRow][targetCol - 1] == grid[targetRow][targetCol] - 1 and grid[targetRow][targetCol - 1] != -1:
                moveList.append((targetRow, targetCol - 1))
                targetCol -= 1
            elif targetCol + 1 < cols and grid[targetRow][targetCol + 1] == grid[targetRow][targetCol] - 1 and grid[targetRow][targetCol + 1] != -1:
                moveList.append((targetRow, targetCol + 1))
                targetCol += 1
            # creates path in reverse order
        if moveList[-1] == (startRow, startCol):
            moveList.pop()
            # if start node is in path then remove it
        playerCollisionCheck(app, self)
        if len(moveList) > 0:
            # print(moveList)
            self.move(moveList, startRow, startCol)

    def makeBFSGrid(self, app): # generates a BFS cost grid from the enemy to the player; resizes as player or enemy moves
        ### https://www.youtube.com/watch?v=hettiSrJjM4&t=596s&ab_channel=TechWithTim english explanations of logic referenced, no code copied
        width = abs(app.player.cy - self.cy)
        height = abs(app.player.cx - self.cx)
        cellSize = 5
        rows = (width // cellSize) + 1
        cols = (height // cellSize) + 1
        grid = [[None] * cols for _ in range(rows)]
        if app.player.cx >= self.cx and app.player.cy >= self.cy: # changing target and starting nodes as player moves
            targetRow, targetCol = rows - 1, cols - 1
            startRow, startCol = 0, 0
        elif app.player.cx >= self.cx and app.player.cy <= self.cy:
            targetRow, targetCol = 0, cols - 1
            startRow, startCol = rows - 1, 0
        elif app.player.cx <= self.cx and app.player.cy >= self.cy:
            targetRow, targetCol = rows - 1, 0
            startRow, startCol = 0, cols - 1
        elif app.player.cx <= self.cx and app.player.cy <= self.cy:
            targetRow, targetCol = 0, 0
            startRow, startCol = rows -1, cols - 1
        # print(startRow, startCol)
        grid[startRow][startCol] = 0
        for i in range(rows):
            for j in range(cols):
                if checkIntersection(app, (self.cx + (j - startCol) * cellSize, self.cy + (i - startRow) * cellSize)): # marks all walls as -1 on the grid
                    grid[i][j] = -1
        if self.isImpossible(grid): # if there is no solution then return
            return grid, targetRow, targetCol, startRow, startCol
        while grid[targetRow][targetCol] == None:
            hasExpanded = False
            if grid[targetRow][targetCol] == -1 or grid[startRow][startCol] == -1: # safety exception case to terminate infinite loop
                break
            # print(grid[targetRow][targetCol], targetRow, targetCol)
            for i in range(rows):
                for j in range(cols):
                    if grid[i][j] != None and grid[i][j] != -1:
                        if i - 1 >= 0 and grid[i - 1][j] == None:
                            grid[i - 1][j] = grid[i][j] + 1
                            hasExpanded = True
                        if i + 1 < rows and grid[i + 1][j] == None:
                            grid[i + 1][j] = grid[i][j] + 1
                            hasExpanded = True
                        if j - 1 >= 0 and grid[i][j - 1] == None:
                            grid[i][j - 1] = grid[i][j] + 1
                            hasExpanded = True
                        if j + 1 < cols and grid[i][j + 1] == None:
                            grid[i][j + 1] = grid[i][j] + 1
                            hasExpanded = True
            if not hasExpanded: # if frontier cannot expand further b/c of walls then break
                break
        return grid, targetRow, targetCol, startRow, startCol
    
    def move(self, moveList, currRow, currCol):
        # print(moveList)
        targetRow, targetCol = moveList.pop()
        # print(targetRow, currRow, targetCol, currCol)
        if targetRow > currRow:
            if self.cy > app.player.cy: # changes direction of movement depending on quadrant b/c start/target nodes are different
                self.cy -= self.speed
            elif self.cy < app.player.cy:
                self.cy += self.speed
        elif targetRow < currRow:
            if self.cy > app.player.cy:
                self.cy -= self.speed
            elif self.cy < app.player.cy:
                self.cy += self.speed
        elif targetCol > currCol:
            if self.cx > app.player.cx:
                self.cx -= self.speed
            elif self.cx < app.player.cx:
                self.cx += self.speed
        elif targetCol < currCol:
            if self.cx > app.player.cx:
                self.cx -= self.speed
            elif self.cx < app.player.cx:
                self.cx += self.speed
    
    def isImpossible(self, grid):
        if [-1] * len(grid[0]) in grid: return True
        for j in range(len(grid[0])):
            hasWall = True
            for i in range(len(grid)):
                if grid[i][j] != -1:
                    hasWall = False
                    break
            if hasWall: return True
        return hasWall
    
                    

