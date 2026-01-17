# graphics.py
# Simplified John Zelle–style graphics library
# Suitable for games and coursework
# FIXED for animation and movement

# GROUP NAMES            ID             
# TOFIK AHMED          1743/14
# KEYRADIN AMAN        3235/14
# KUBSA MELKAMU         
# HAMZA JEMAL
# MIHIRET WUBSHET



import tkinter as tk
import time

# =========================
# Graph Window
# =========================
class GraphWin:
    def __init__(self, title="Graphics Window", width=400, height=400):
        self.root = tk.Tk()
        self.root.title(title)
        self.width = width
        self.height = height

        self.canvas = tk.Canvas(self.root, width=width, height=height)
        self.canvas.pack()

        self.root.resizable(False, False)
        self.lastKey = None

        self.root.bind("<Key>", self._keyPressed)
        self.canvas.focus_set()

    def _keyPressed(self, event):
        self.lastKey = event.keysym

    def checkKey(self):
        key = self.lastKey
        self.lastKey = None
        return key

    def getMouse(self):
        self.clicked = False

        def mouseClick(event):
            self.clicked = True
            self.mouseX = event.x
            self.mouseY = event.y

        self.canvas.bind("<Button-1>", mouseClick)

        while not self.clicked:
            self.update()

        return Point(self.mouseX, self.mouseY)

    def update(self):
        self.root.update_idletasks()
        self.root.update()

    def close(self):
        self.root.destroy()


# =========================
# Basic Geometry
# =========================
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


# =========================
# Base Shape (for movement)
# =========================
class Shape:
    def move(self, dx, dy):
        self.win.canvas.move(self.id, dx, dy)


# =========================
# Text
# =========================
class Text(Shape):
    def __init__(self, point, text):
        self.point = point
        self.text = text
        self.id = None
        self.size = 12

    def setSize(self, size):
        self.size = size
        if self.id:
            self.win.canvas.itemconfig(self.id, font=("Arial", self.size))

    def setText(self, text):
        self.text = text
        if self.id:
            self.win.canvas.itemconfig(self.id, text=text)

    def draw(self, win):
        self.win = win
        self.id = win.canvas.create_text(
            self.point.x,
            self.point.y,
            text=self.text,
            font=("Arial", self.size)
        )


# =========================
# Line
# =========================
class Line(Shape):
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        self.id = None

    def draw(self, win):
        self.win = win
        self.id = win.canvas.create_line(
            self.p1.x, self.p1.y,
            self.p2.x, self.p2.y
        )


# =========================
# Rectangle
# =========================
class Rectangle(Shape):
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        self.id = None
        self.fill = ""

    def setFill(self, color):
        self.fill = color
        if self.id:
            self.win.canvas.itemconfig(self.id, fill=color)

    def draw(self, win):
        self.win = win
        self.id = win.canvas.create_rectangle(
            self.p1.x, self.p1.y,
            self.p2.x, self.p2.y,
            fill=self.fill
        )

    def move(self, dx, dy):
        self.p1.x += dx
        self.p1.y += dy
        self.p2.x += dx
        self.p2.y += dy
        super().move(dx, dy)


# =========================
# Circle
# =========================
class Circle(Shape):
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius
        self.id = None
        self.fill = ""

    def setFill(self, color):
        self.fill = color
        if self.id:
            self.win.canvas.itemconfig(self.id, fill=color)

    def draw(self, win):
        self.win = win
        x = self.center.x
        y = self.center.y
        r = self.radius
        self.id = win.canvas.create_oval(
            x - r, y - r,
            x + r, y + r,
            fill=self.fill
        )

    def move(self, dx, dy):
        self.center.x += dx
        self.center.y += dy
        super().move(dx, dy)


# =========================
# Utility
# =========================
def timeSleep(seconds):
    time.sleep(seconds)
