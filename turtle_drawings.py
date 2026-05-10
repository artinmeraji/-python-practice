import turtle

# ── House Drawing ──────────────────────────────────────────────────────────────

def draw_rectangle(t, width, height, color):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

def draw_triangle(t, length, color):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(3):
        t.forward(length)
        t.left(120)
    t.end_fill()

def draw_square(t, size, color):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()

def draw_house(t):
    # House body
    t.penup(); t.goto(-100, -150); t.pendown()
    draw_rectangle(t, 200, 150, "blue")

    # Roof
    t.penup(); t.goto(-120, 0); t.pendown()
    draw_triangle(t, 240, "magenta")

    # Door
    t.penup(); t.goto(-30, -150); t.pendown()
    draw_rectangle(t, 60, 100, "yellow")

    # Window
    t.penup(); t.goto(50, -50); t.pendown()
    draw_square(t, 50, "light blue")


# ── F1 Car Drawing ─────────────────────────────────────────────────────────────

def draw_circle(t, radius, color):
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_f1_car(t):
    # Car body
    t.penup(); t.goto(-100, -50); t.pendown()
    draw_rectangle(t, 200, 50, "red")

    # Rear spoiler
    t.penup(); t.goto(-100, 0); t.pendown()
    draw_rectangle(t, 30, 20, "blue")

    # Front spoiler
    t.penup(); t.goto(70, -10); t.pendown()
    draw_rectangle(t, 30, 10, "blue")

    # Rear wheel
    t.penup(); t.goto(-60, -70); t.pendown()
    draw_circle(t, 20, "black")

    # Front wheel
    t.penup(); t.goto(60, -70); t.pendown()
    draw_circle(t, 20, "black")


# ── Main ───────────────────────────────────────────────────────────────────────

turtle.setup(800, 600)
wn = turtle.Screen()
wn.title("Turtle Drawings — House & F1 Car")

artist = turtle.Turtle()
artist.speed(3)

# Comment/uncomment to switch drawings:
draw_house(artist)
# draw_f1_car(artist)

artist.hideturtle()
turtle.done()
