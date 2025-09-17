from cmu_graphics import *
from TP_Shadows import *
# from TP_Drawing import *

### map functions ###############################################################

def updateMap(app, dx, dy): # moves "camera"
    for i in range(len(app.mapList)):
        obj = app.mapList[i]
        app.mapList[i] = (obj[0]+dx, obj[1]+dy, obj[2], obj[3])
    for i in range(len(app.enemyList)):
        app.enemyList[i].cx += dx
        app.enemyList[i].cy += dy
    for i in range(len(app.keyList)):
        app.keyList[i] = (app.keyList[i][0] + dx, app.keyList[i][1] + dy)

def updatePlayer(app, dx, dy):
    app.player.cx += dx
    app.player.cy += dy