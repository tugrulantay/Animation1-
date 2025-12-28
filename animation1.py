import turtle
import colorsys


def draw_galaxy():
    turtle.bgcolor('black')
    turtle.speed(0)
    turtle.hideturtle()
    turtle.colormode(255)

    n = 36  # number of colors
    hues = [x / n for x in range(n)]

    for i in range(360):
        color = colorsys.hsv_to_rgb(hues[i % n], 1, 1)
        r, g, b = [int(x * 255) for x in color]
        turtle.pencolor(r, g, b)
        turtle.forward(i * 2)
        turtle.right(59)


if __name__ == "__main__":
    draw_galaxy()
    turtle.done()
