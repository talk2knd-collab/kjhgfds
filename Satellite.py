import pgzrun
import random
from time import time

WIDTH=800
HEIGHT=600

satellites=[]
lines=[]
next_satellite=0

start_time=0
end_time=0
total_time=0

number_of_satellites=8

def create_satellite():
    for i in range(0,number_of_satellites):
        rocket=Actor("rocket")
        rocket.pos=random.randint(40,WIDTH-40),random.randint(40,HEIGHT-40)
        satellites.append("rocket")
    start_time=time()
    
def draw():
    screen.blit("background",(0,0))
    number=1
    for i in satellites:
        screen.draw.text(str(number),(i.pos[0],i.pos[1]+20))
        i.draw()
        number+=1

create_satellite()
pgzrun.go()

