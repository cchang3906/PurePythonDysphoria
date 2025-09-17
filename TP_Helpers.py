import math
from TP_Shadows import *
from TP_Map import *
### helper functions ############################################################

def checkKeyInteract(app):
    for key in app.keyList:
        if distance(app.player.cx, app.player.cy, key[0], key[1]) < 2 * app.player.radius:
            return key

def checkNearGate(app):
    x, y, width, height = app.mapList[-1]  
    if app.keyList != [] and x - width // 2 <= app.player.cx <= x + width // 2:
        if app.player.cy >= y - 100:
            return True

def checkIntersection(app, obj):
    for x, y, boxWidth, boxHeight in app.mapList:
        if inBox(obj[0], obj[1], x, y, boxWidth, boxHeight):
            return True
    return False

def staminaCheck(app):
    # print(app.player.dash, app.player.dashOnCooldown)
    if not app.player.dash and not app.player.dashOnCooldown and app.player.stamina < 100:
        app.player.stamina += 1
        if app.player.spotlightSize < 150:
            app.player.spotlightSize += 5
    if app.height != 800 or app.width != 800: # prevent screen resize
        app.height, app.width = 800, 800

def enemyCollision(app, obj):
    for enemy in app.enemyList:
        # print(distance(enemy.cx, enemy.cy, obj[0], obj[1]))
        if distance(enemy.cx, enemy.cy, obj[0], obj[1]) <= 20:
            enemy.health -= 50
            if enemy.health <= 0:
                app.enemyList.remove(enemy)
            return True
    return False

def playerCollisionCheck(app, enemy):
    if distance(app.player.cx, app.player.cy, enemy.cx, enemy.cy) < enemy.radius + app.player.radius:
        app.player.health -= 35
        app.enemyList.remove(enemy)
        app.damageTaken = True

def aggroCheck(app):
    for i in app.enemyList:
        if distance(app.player.cx, app.player.cy, i.cx, i.cy) < i.sightRange:
            i.findPath(app)

def distance(x0, y0, x1, y1):
    return math.sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)

def getRadiusEndpoint(cx, cy, r, theta):
    return (cx + r*math.cos(math.radians(theta)),
            cy - r*math.sin(math.radians(theta)))

def getAngleToEndpoint(cx, cy, targetX, targetY):
    angle = math.degrees(math.atan2(targetX-cx, cy-targetY)) % 360
    return angle

def checkOnMap(app):
    edge = [] # edge detection for collision rendering
    for x, y, boxWidth, boxHeight in app.mapList:
        foo, _, direction = findPerspective(x, y, boxWidth, boxHeight, app.player.cx, app.player.cy)
        if direction == 'right' and inBoxLeft(x, boxWidth, app.player.cx, app.player.radius + 5):
            app.playerCx = (x - boxWidth / 2) - app.player.radius - 5
            edge.append('r')
        elif direction == 'left' and inBoxRight(x, boxWidth, app.player.cx, app.player.radius + 5):
            app.playerCx = (x + boxWidth / 2) + app.player.radius + 5
            edge.append('l')
        elif direction == 'up' and inBoxTop(y, boxHeight, app.player.cy, app.player.radius + 5):
            app.playerCy = (y - boxHeight / 2) - app.player.radius - 5
            edge.append('d')
        elif direction == 'down' and inBoxBottom(y, boxHeight, app.player.cy, app.player.radius + 5):
            app.playerCy = (y + boxHeight / 2) + app.player.radius + 5
            edge.append('u')
    return edge
        
def inBox(x, y, cx, cy, boxWidth, boxHeight):
    return (cx - (x + boxWidth / 2) <= 0 and cx - (x - boxWidth / 2) >= 0 and cy - (y + boxHeight / 2) <= 0 and cy - (y - boxHeight / 2) >= 0)

def inBoxLeft(x, boxWidth, cx, radius):
    return ((x - boxWidth / 2) - cx <= radius)
    
def inBoxRight(x, boxWidth, cx, radius):
    return (cx - (x + boxWidth / 2) <= radius)

def inBoxTop(y, boxHeight, cy, radius):
    return ((y - boxHeight / 2) - cy <= radius)

def inBoxBottom(y, boxHeight, cy, radius):
    return (cy - (y + boxHeight / 2) <= radius)
