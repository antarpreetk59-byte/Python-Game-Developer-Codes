import ctypes
try:
    ctypes.windll.shcore.SetProcessDPIAwareness(1)
except:
    ctypes.windll.user32.SetProcessDPIAware()


import pgzrun

WIDTH = 800
HEIGHT = 600

def draw():
    screen.fill("skyblue")
    
    screen.draw.filled_rect(Rect(0, 450, 800, 150), "green")
    
    def draw_cloud(x, y):
        screen.draw.filled_circle((x, y), 30, "white")
        screen.draw.filled_circle((x + 30, y + 10), 35, "white")
        screen.draw.filled_circle((x + 60, y), 30, "white")
    
    draw_cloud(150, 200)
    draw_cloud(450, 250)
    draw_cloud(300, 170)
    
    import math
    screen.draw.filled_circle((650, 150), 60, "yellow")
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        x1 = 650 + 70 * math.cos(rad)
        y1 = 150 + 70 * math.sin(rad)
        x2 = 650 + 110 * math.cos(rad)
        y2 = 150 + 110 * math.sin(rad)
        screen.draw.line((x1, y1), (x2, y2), "yellow")
    
    screen.draw.filled_rect(Rect(300, 300, 200, 150), "peachpuff")
    #screen.draw.filled_polygon([(270, 300), (400, 180), (530, 300)], "red")
    screen.draw.filled_rect(Rect(370, 370, 60, 80), "saddlebrown")
    screen.draw.filled_rect(Rect(320, 330, 40, 40), "lightblue")

pgzrun.go()
