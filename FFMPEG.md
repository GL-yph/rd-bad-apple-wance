## Extracting frames

So, you got yourself a copy of the Bad Apple video. Now we have to prepare it for the horrors that follow. And the one tool that will help us on that journey is **ffmpeg**.

If you don't have it set up, first of all, why? Second, install it. Then, open the terminal in the same folder as the video (`Bad Apple!!.webm` in my case, the name and extension may differ, but it doesn't really matter, just input **your filename** there) and input this command:

```bash
ffmpeg -i "Bad Apple!!.webm" -vf "format=gray,scale=8:6" "Bad Apple_mask.mp4"
```

There my initial file was `Bad Apple!!.webm` and the resulting grayscale 8x6 video is `Bad Apple_mask.mp4` in the same folder. Create the **"frames" folder** in it. Now the individual frames have to be collected into the new folder:

```bash
ffmpeg -i "Bad Apple_mask.mp4" -fps_mode passthrough frames/%04d.png
```

There you have it! A "frames" folder ready to be used by `script.py`. The script has to be launched from the same folder that has both videos, then it'll work correctly