import time
import board
import neopixel
import adafruit_fancyled.adafruit_fancyled as fancy
import math
import random

#change based on your hardware
pixel_pin = board.GP0
num_pixels = 100

#change to 
analagous = True # set to False for a balanced pallet

#Pallet settings
root=0.01
num_colours = 6
saturation = 0.8
variation = 0.05


#movement settings
steps=5
sleep_time = 0.01

#brightness settings
new_colour_prob = 2

pixels = neopixel.NeoPixel(pixel_pin, num_pixels, brightness=0.3, auto_write=False)
colours = []

def build_analagous_pallet(root, number, saturation = 1.0, value = 1.0, variation=0.1):
    colours = []
    iseven = True
    if number // 2 == 1: 
        iseven = False
        colours.append(fancy.CHSV(root, saturation, value))
    for i in range(number // 2):
        if iseven:
            colours.append(fancy.CHSV(root+(variation/2)+variation*i, saturation, value))
            colours.append(fancy.CHSV(root-(variation/2)-variation*i, saturation, value))
        else:
            colours.append(fancy.CHSV(root+variation*(i+1), saturation, value))
            colours.append(fancy.CHSV(root-variation*(i+1), saturation, value))
    return colours
    
def build_balanced_pallet(root, number, saturation = 1.0, value=0.5):
    colours = []
        
    for i in range(number):
        colours.append(fancy.CHSV(root+i*(1/number), saturation, value))

    return colours

if analagous == True:    
    colours = build_analagous_pallet(root, num_colours, saturation=saturation, variation=variation)
else:
    colours = build_balanced_pallet(root, num_colours, saturation=saturation)

hsv_pixels = [fancy.CHSV(0.0, 0.0, 0.0)]*num_pixels

while True:
    pixel = random.randint(0,num_pixels-1)
    if random.randint(0,new_colour_prob) == 0:
        new_colour = colours[random.randint(0,num_colours-1)]
        black = False
    else:
        black = True
        new_colour = fancy.CHSV(hsv_pixels[pixel].hue,hsv_pixels[pixel].saturation,0.0)
        
    for i in range(steps):
        #need to deal with the previous colour being black
        if hsv_pixels[pixel].saturation == 0 :
            #set the hue and saturation now?
            hsv_pixels[pixel].hue = new_colour.hue
            hsv_pixels[pixel].saturation = new_colour.saturation
        pixels[pixel] = fancy.mix(hsv_pixels[pixel], new_colour, i/steps).pack()
        if black:
            hsv_pixels[pixel] = fancy.CHSV(0.0,0.0,0.0)
        pixels.show()
        time.sleep(sleep_time)
    
    hsv_pixels[pixel] = new_colour
    pixels[pixel] = hsv_pixels[pixel].pack()
    pixels.show()
