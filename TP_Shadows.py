### shadow math functions ######################################################

def findPerspective(cx, cy, width, height, cx1, cy1):
    if (cy >= cy1 and cx >= cx1):
        point1 = (cx + width / 2, cy - height / 2)
        point2 = (cx - width / 2, cy + height / 2)
        direction = 'up-right'
        if cx - width / 2 <= cx1 <= cx + width / 2:
            point1 = (cx + width / 2, cy - height / 2)
            point2 = (cx - width / 2, cy - height / 2)
            direction = 'up'
        elif cy - height / 2 <= cy1 <= cy + height / 2:
            point1 = (cx - width / 2, cy - height / 2)
            point2 = (cx - width / 2, cy + height / 2)
            direction = 'right'
    elif (cy <= cy1 and cx <= cx1):
        point1 = (cx + width / 2, cy - height / 2)
        point2 = (cx - width / 2, cy + height / 2)
        direction = 'down-left'
        if cx - width / 2 <= cx1 <= cx + width / 2:
            point1 = (cx + width / 2, cy + height / 2)
            point2 = (cx - width / 2, cy + height / 2)
            direction = 'down'
        elif cy - height / 2 <= cy1 <= cy + height / 2:
            point1 = (cx + width / 2, cy - height / 2)
            point2 = (cx + width / 2, cy + height / 2)
            direction = 'left'
    elif (cy <= cy1 and cx >= cx1):
        point1 = (cx + width / 2, cy + height / 2)
        point2 = (cx - width / 2, cy - height / 2)
        direction='down-right'
        if cx - width / 2 <= cx1 <= cx + width / 2:
            point1 = (cx + width / 2, cy + height / 2)
            point2 = (cx - width / 2, cy + height / 2)
            direction = 'down'
        elif cy - height / 2 <= cy1 <= cy + height / 2:
            point1 = (cx - width / 2, cy - height / 2)
            point2 = (cx - width / 2, cy + height / 2)
            direction = 'right'
    elif (cy >= cy1 and cx <= cx1):
        point1 = (cx + width / 2, cy + height / 2)
        point2 = (cx - width / 2, cy - height / 2)
        direction = 'up-left'
        if cx - width / 2 <= cx1 <= cx + width / 2:
            point1 = (cx + width / 2, cy - height / 2)
            point2 = (cx - width / 2, cy - height / 2)
            direction = 'up'
        elif cy - height / 2 <= cy1 <= cy + height / 2:
            point1 = (cx + width / 2, cy - height / 2)
            point2 = (cx + width / 2, cy + height / 2)
            direction = 'left'
    return point1, point2, direction

def deriveSlope(x0, y0, x1, y1):
    if x0 == x1: return None
    return (y1 - y0) / (x1 - x0)

def findIntercept(app, slope, x, y, direction):
    if direction == 'up-right':
        x1, y1 = app.width, slope * (app.width - x) + y
    elif direction == 'up-left':
        x1, y1 = 0, slope * (-x) + y
    elif direction == 'down-right':
        x1, y1 = app.width, slope * (app.width - x) + y
    elif direction == 'down-left':
        x1, y1 = 0, slope * (-x) + y
    elif direction == 'up':
        if slope == None: x1, y1 = x, app.height
        else: x1, y1 = x + (app.height - y) / slope, app.height
    elif direction == 'down':
        if slope == None: x1, y1 = x, 0
        else: x1, y1 = x + (-y) / slope, 0
    elif direction == 'right':
        x1, y1 = app.width, slope * (app.width - x) + y
    elif direction == 'left':
        x1, y1 = 0, slope * (- x) + y
    return (x1, y1)