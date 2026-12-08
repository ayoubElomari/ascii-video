# ASCII video

Turns images and a live webcam feed into text characters in the terminal. A small Python and OpenCV project from 2024.

## How it works

1. The picture is scaled down to 50 by 50 pixels.
2. Each pixel's brightness picks a character from ` .;coPO?@●`, darkest to brightest.
3. Canny edge detection runs on the same small picture, and the edges are drawn over the result so shapes stay readable.

## Running it

```
pip install -r requirements.txt
python img_ascii_v2.py   # asks for the path of an image
python video_ascii.py    # reads the webcam
```

## Status

A small experiment, not maintained. I have not run it recently. `utils.py` also holds filters I tried and did not keep in the final path.
