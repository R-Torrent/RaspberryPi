import time
from machine import Pin
from neopixel import NeoPixel
import random

strip = NeoPixel(Pin(28), 15)

while True:

    red = random.getrandbits(8)
    green = random.getrandbits(8)
    blue = random.getrandbits(8)

    for i in range(15):

            strip[i] = (red, green, blue)

            time.sleep(0.1)

            strip.write()