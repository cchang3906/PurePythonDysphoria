from cmu_graphics import *
from TP_Map import *
from TP_Shadows import *
from TP_Helpers import *

### drawing functions ####################################################
    
def drawShadow(edge1x, edge1y, edge2x, edge2y, inter1x, inter1y, inter2x, inter2y):
    drawPolygon(edge1x, edge1y, edge2x, edge2y, inter1x, inter1y, inter2x, inter2y, opacity=90)

def drawSpotlight(app):
    drawCircle(app.player.cx, app.player.cy, app.player.spotlightSize, fill=gradient('gold', 'black'))

def shakeScreen(app):
    shakeConst = 7
    if app.shakedxdy > 0:
        app.shakedxdy += 1
        updateMap(app, shakeConst, shakeConst)
        updatePlayer(app, shakeConst, shakeConst)
    elif app.shakedxdy < 0:
        app.shakedxdy -= 1
        updateMap(app, -shakeConst, -shakeConst)
        updatePlayer(app, -shakeConst, -shakeConst)
    if app.shakedxdy == 2:
        app.shakedxdy = -1
        app.shakeCount += 1
    elif app.shakedxdy == -2:
        app.shakedxdy = 1
        app.shakeCount += 1
    if app.shakeCount == 2 and app.shakeScreen:
        app.shakeScreen = False
        app.shakeCount = 0
    
def checkDash(app):
    if app.player.dash:
        dash(app)
        if app.player.spotlightSize > app.player.minimalSpotlight:
            app.player.spotlightSize -= 10
    if app.player.dashOnCooldown:
        app.player.dash = False
        app.tick += 1
        if app.tick >= 0:
            app.player.dashOnCooldown = False

def dash(app):
    if app.player.direction == 'up':
        updateMap(app, 0, app.player.dashDistance)
    elif app.player.direction == 'down':
        updateMap(app, 0, -app.player.dashDistance)
    elif app.player.direction == 'left':
        updateMap(app, app.player.dashDistance, 0)
    elif app.player.direction == 'right':
        updateMap(app, -app.player.dashDistance, 0)
    edge = checkOnMap(app)
    if edge != []:
        if app.player.direction == 'up':
            updateMap(app, 0, -app.player.dashDistance)
        elif app.player.direction == 'down':
            updateMap(app, 0, app.player.dashDistance)
        elif app.player.direction == 'left':
            updateMap(app, -app.player.dashDistance, 0)
        elif app.player.direction == 'right':
            updateMap(app, app.player.dashDistance, 0)
    app.tick += 1
    if app.tick > 3:
        app.player.dash = False
        app.player.dashOnCooldown = True
        app.tick = -10
        app.player.stamina -= 40
        app.player.recovering = True

def drawBullets(app):
    for i in range(len(app.player.bullets)):
        if app.player.bullets[i] != (None, None):
            drawRect(app.player.bullets[i][0], app.player.bullets[i][1], 50, 2, fill='yellow', align='center', rotateAngle = 90 + app.player.bulletAngle[i])

def drawKeys(app):
    for key in app.keyList:
        # print(key)
        drawCircle(key[0], key[1], 5, fill='red')

def drawBlood(app, bloodOpacity):
    drawCircle(app.player.cx, app.player.cy, app.width, fill=gradient('black', 'red'), opacity=bloodOpacity)

def drawDarkness(app):
    drawRect(0, 0, app.width, app.height)

def drawHealth(app):
    if app.player.health > 0:
        drawRect(20, 20, app.player.health * 3, 20, fill='red')
    drawStatBorder(20, 300, 4)
    
def drawStatBorder(y, width, boxCount):
    for i in range(boxCount):
        drawRect(20 + (width / boxCount * i), y, width / boxCount, 20, fill=None, borderWidth=2, border='black')

def drawStamina(app):
    if app.player.stamina > 0:
        drawRect(20, 60, app.player.stamina * 2, 20, fill='green')
    drawStatBorder(60, 200, 3)

def drawBulletCount(app):
    drawLabel(f'{app.player.bulletCount}', 50, 100, fill='white', font='monospace', size=20)

def drawMap(app):
    for i, j, boxWidth, boxHeight in app.mapList[:-1]:
        drawRect(i, j, boxWidth, boxHeight, align='center')
        if distance(app.player.cx, app.player.cy, i, j) < app.player.sightRange: # draw shadows if player is close enough
            point1, point2, direction = (findPerspective(i, j, boxWidth, boxHeight, app.player.cx, app.player.cy)) 
                # find points shadows are extending from which depends on angle btw player and wall
            slope1, slope2 = deriveSlope(app.player.cx, app.player.cy, point1[0], point1[1]), deriveSlope(app.player.cx, app.player.cy, point2[0], point2[1])
                # derive slope of the two lines that shadows are extending from
            inter1, inter2 = findIntercept(app, slope1, point1[0], point1[1], direction), findIntercept(app, slope2, point2[0], point2[1], direction)
                # find intercepts to the edges of the canvas from the two lines that shadows are extending from
            shadowPoints = [point1[0], point1[1], point2[0], point2[1], inter2[0], inter2[1], inter1[0], inter1[1]]
            drawShadow(*shadowPoints)

def drawEnemies(enemyList):
    for i in range(len(enemyList)):
        drawCircle(enemyList[i].cx, enemyList[i].cy, enemyList[i].radius, fill='black') 