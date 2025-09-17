from cmu_graphics import *
from TP_Classes import *
from TP_Helpers import *
from TP_Drawing import *
from TP_Map import *

### app functions ###############################################################

def onAppStart(app):
    app.mapList = [(200, 500, 300, 100), (700, 500, 400, 100), # bottom wall of bottom corridor
                   (365, 500, 10, 100), (385, 500, 10, 100), (405, 500, 10, 100), (425, 500, 10, 100), (445, 500, 10, 100), (465, 500, 10, 100), (485, 500, 10, 100), # gate on bottom corridor
                   (460, 300, 475, 100), # top wall of bottom corridor
                   (90, 300, 50, 300), (90, -25, 50, 300), (90, -275, 50, 150), # left wall of left corridor
                   (252, 150, 60, 300), (250, -180, 60, 300), # right wall of left corridor
                    (500, -350, 800, 50), # top wall of right corridor
                   (875, 250, 50, 500), (875, -200, 50, 310), # right wall of right corridor
                    (675, -75, 50, 550), # left wall of right corridor
                    ]
    app.roomList = [[(75, -85, 15, 100), (0, -85, 15, 100), (-75, -85, 15, 100), (75, 85, 15, 100), (0, 85, 10, 100), (-75, 85, 15, 100), Enemy(0, 0, 10)], # room designs
                    [*Room(0, 0, 150, 150).makeRoom(app.mapList, 'right'), *Room(20, 0, 50, 50).makeRoom(app.mapList, 'left')],
                    [*Room(85, -100, 120, 100).makeRoom(app.mapList, 'left'), (25, -50, 30, 25), (25, -85, 30, 45),
                     *Room(85, 100, 120, 100).makeRoom(app.mapList, 'left'), (25, 50, 30, 25), (25, 85, 30, 45),
                     *Room(-85, -100, 120, 100).makeRoom(app.mapList, 'right'), (-25, -50, 30, 25), (-25, -85, 30, 45), Enemy(-85, -100, 10),
                    *Room(-85, 100, 120, 100).makeRoom(app.mapList, 'right'), (-25, 50, 30, 25), (-25, 85, 30, 45)
                     ],
                    [(75, -70, 100, 20), (75, 70, 100, 20), (-85, -70, 100, 20), (-85, 70, 100, 20), Enemy(75, -85, 10)]
                    ]
    app.enemyList = [Enemy(375, -250, 10), Enemy(150, -300, 10), Enemy(360, 200, 10), Enemy(790, -300, 10)]
    app.leftCorrRoom1 = Room(-50, 137, 300, 300)
    app.leftCorrRoom2 = Room(400, -10, 300, 300)
    app.leftCorrRoom3 = Room(-50, -180, 300, 300)
    app.rightCorrRoom1 = Room(1030, -20, 300, 300)
    app.yardRoom = Room(375, -250, 70, 70)
    app.mapList += (app.leftCorrRoom1.makeRoom(app.mapList, 'right') + app.leftCorrRoom2.makeRoom(app.mapList, 'left')
                    + app.leftCorrRoom3.makeRoom(app.mapList, 'right') + app.rightCorrRoom1.makeRoom(app.mapList, 'left')
                    + app.yardRoom.makeRoom(app.mapList, 'left'))
    app.mapList += (app.leftCorrRoom1.selectRoom(app.roomList) + app.leftCorrRoom2.selectRoom(app.roomList)
                    + app.leftCorrRoom3.selectRoom(app.roomList) + app.rightCorrRoom1.selectRoom(app.roomList))
    app.keyList = [(375, -250), (-50, -180), (1030, -20)]
    app.mapList.append((430, 455, 200, 10)) # barrier
    app.player = Player()
    app.shakedxdy = 1
    app.shakeCount = 0
    app.shakeScreen = False
    app.damageTaken = False
    app.bloodOpacity = 100
    app.tick = 0
    app.gameOver = False
    app.gameWon = False
    app.gameEnd = False
    app.gameOverOpacity = 0

def redrawAll(app):
    if app.gameOver:
        drawBlood(app, 100)
        drawMap(app)
        if app.gameOverOpacity >= 150:
            drawDarkness(app)
            return
    drawDarkness(app)
    drawSpotlight(app)
    if app.damageTaken:
        drawBlood(app, app.bloodOpacity)
    drawEnemies(app.enemyList)
    drawKeys(app)
    drawMap(app)
    drawBullets(app)
    drawRect(app.player.cx, app.player.cy, 2 * app.player.radius, 2 * app.player.radius, rotateAngle = app.player.angle, align='center') # draw player
    drawHealth(app)
    drawStamina(app)
    drawBulletCount(app)
    if checkKeyInteract(app):
        x, y = checkKeyInteract(app)
        drawLabel("'E' to pick up", x, y - 20, font='monospace')
    if checkNearGate(app):
        drawLabel(f"{len(app.keyList)} keys", 400, 435, font='monospace')
    if app.gameEnd:
        drawDarkness(app)
        drawLabel("Fin.", 400, 400, font='monospace', size=50, fill='white')

def onStep(app):
    if app.gameWon: 
        if app.mapList[0][1] < 200:
            app.gameEnd = True
        return
    elif app.gameOver: 
        if app.gameOverOpacity < 150:
            app.gameOverOpacity += 5
        return
    staminaCheck(app)
    aggroCheck(app)
    i = 0
    while i < app.player.bulletCount:
        if app.player.bullets[i] != (None, None):
            app.player.bullets[i] = getRadiusEndpoint(app.player.bullets[0][0], app.player.bullets[0][1], app.player.bulletSpeed, 270 - app.player.bulletAngle[i])
            if enemyCollision(app, app.player.bullets[i]):
                app.player.bullets.pop(i)
                app.player.bulletCount -= 1
                app.player.bulletAngle.pop(i)
                continue
            if checkIntersection(app, app.player.bullets[i]):
                app.player.bullets.pop(i)
                app.player.bulletCount -= 1
                app.player.bulletAngle.pop(i)
        i += 1
    if app.damageTaken:
        shakeScreen(app)
        app.bloodOpacity -= 10
        if app.bloodOpacity == 0:
            app.damageTaken = False
            app.shakeCount = 0
            app.bloodOpacity = 100
        if app.player.health <= 0:
            app.gameOver = True
    elif app.shakeScreen:
        shakeScreen(app)
    checkDash(app)
    if app.keyList == []:
        app.mapList.pop(-1)
        for i in range(7):
            app.mapList.pop(2)
            app.gameWon = True


def onMousePress(app, mouseX, mouseY):
    if app.gameOver or app.gameWon: return
    app.player.bulletAngle += [getAngleToEndpoint(app.player.cx, app.player.cy, mouseX, mouseY) - 180]
    for i in range(len(app.player.bullets)):
        if app.player.bullets[i] == (None, None):
            app.player.bullets[i] = getRadiusEndpoint(app.player.cx, app.player.cy, app.player.radius, app.player.bulletAngle[i])
            break
    if app.player.bullets != []:
        app.shakeScreen = True
    # print(app.player.bullets)

def onMouseMove(app, mouseX, mouseY):
    if app.gameOver: return
    angle = getAngleToEndpoint(app.player.cx, app.player.cy, mouseX, mouseY)
    app.player.angle = angle

def onKeyHold(app, keys):
    if app.gameOver or app.gameEnd: return
    if 'w' in keys and 'u' not in checkOnMap(app) and 's' not in keys:
        app.player.direction = 'up'
        updateMap(app, 0, app.player.speedy)
    if 'a' in keys and 'l' not in checkOnMap(app) and 'd' not in keys:
        app.player.direction = 'left'
        updateMap(app, app.player.speedx, 0)
    if 'd' in keys and 'r' not in checkOnMap(app) and 'a' not in keys:
        app.player.direction = 'right'
        updateMap(app, -app.player.speedx, 0)
    if 's' in keys and 'd' not in checkOnMap(app) and 'w' not in keys:
        app.player.direction = 'down'
        updateMap(app, 0, -app.player.speedy)

def onKeyPress(app, key):
    if app.gameOver or app.gameEnd: 
        if key == 'r':
            onAppStart(app)
        return
    if key == 'space' and not app.player.dashOnCooldown and app.player.stamina > 0:
        app.player.dash = True
    if key == 'e':
        if checkKeyInteract(app):
            selectedKey = checkKeyInteract(app)
            app.keyList.remove(selectedKey)

### main ########################################################################

def main():
    runApp(800, 800)
    
main()