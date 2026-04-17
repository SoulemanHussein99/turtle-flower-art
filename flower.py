from turtle import *
import colorsys as cs

speed(0)
pensize(2)
bgcolor("black")
left(90)
penup()
setposition(0,-40)
color("green")
backward(250)
pendown()
forward(150)
hideturtle()



def leave ():
    for i in range(1):
        for j in range(16):
            right(90)
            color("green")
            circle(150 - j * 10, 90)
            left(90)
            circle(150 - j * 10, 90)
            right(180)
        
            
def flower():
    for i in range(18):
        for j in range(20):
            right(90)
            color("red")
            circle(120 - j * 6, 90)
            left(90)
            circle(120 - j * 6, 90)
            right(180)
        pencolor("white")
        begin_fill()
        circle (60,20)
        end_fill()
    #color("white")
    #begin_fill()
    #circle (60)
    #end_fill()
        
right(30)
leave()
left(150)
leave()
right(120)
forward(200)
penup()
setposition(60,120)
pendown()
flower()

done()
        
        
