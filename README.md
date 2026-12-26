# Bad Apple on Rhythm Doctor's windows

A funny idea that made my laptop's 4070 scream for help. Also, sorry to whoever launched this on their machine and got kicked out of the call...

## How it works

1. in the in-game editor set up room (white), song, bpm, whatever your heart desires
2. grab the original video, compress it into 8x6 frames in grayscale (bigger ones are just going to destroy my system, you do that at your own risk)
3. I seem to have lost the file that generated the initial window dance settings (as i'm uploading this exactly 7 months later), but you can look them up in the `.rdlevel`, nothing complicated. Just **NewWindowDance** and **WindowResize** for each y = 0..47. Don't forget to reorder them to make them look nicer
4. `script.py` generates a file, which contains the window dance hide/show settings ready for copy-paste
5. paste that bad boy into the `.rdlevel` file and you're pretty much good to go if you add the finishing stuff in the editor

Made the `.rdzip` specifically for this repository for your convenience (if you still wanna test it). Just give this file to the game, it'll know what to do with it. In the original video the `test_level.rdlevel` file was used

## Will this be on rhythm.cafe?

It won't. If you found this, consider yourself lucky, as this repository won't be posted on YouTube (from where you probably found this account)

## Showcase link

[Bad Apple, but played on RD's windows](https://youtu.be/p2ovoH4GhGg)