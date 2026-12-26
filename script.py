# looking back, this is just sad. don't do this like me, write better code
# but hey, if it works, it works

from PIL import Image
import numpy as np

state = [True] * 48
bar = 1 # step 1 max 126 
beat = 1 # step 0.25
prev = 0

# range(1, 6573)
# these precise ones actually sync with the music (yes, the 3.275 step IS necessary)
# ... and make my laptop's life a tiny bit less miserable for what it has to endure
for frame in np.arange(35, 6573, 3.275):
    id = int(frame)
    if id == prev:
        continue
    img = Image.open("frames/{:04d}.png".format(id))
    pixels = img.load()
    for x in range(8):
        for y in range(6):
            window = x + y * 8
            r, g, b = pixels[x, y]
            if r >= 128:
                if state[window] == False:
                    state[window] = True
                    with open("output.txt", "a") as f:
                        f.write('\t\t{ "bar": '+ str(bar) + ', "beat": ' + str(beat) + ', "y": ' + str(window) + ', "type": "HideWindow", "show": true },\n')
            elif state[window] == True:
                state[window] = False
                with open("output.txt", "a") as f:
                    f.write('\t\t{ "bar": '+ str(bar) + ', "beat": ' + str(beat) + ', "y": ' + str(window) + ', "type": "HideWindow", "show": false },\n')
    beat += 0.25
    prev = id
    try:
        if int(beat) == beat:
            beat = int(beat)
    except:
        pass
    if beat == 5:
        beat = 1
        bar += 1
    if bar == 126:
        print("{:04d}.png".format(id))
        break
