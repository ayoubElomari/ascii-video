import cv2
import os
from img_ascii_v2 import convert_image_ascii
from utils import get_np_img


def print_video(video_path, ratio):
    vidcap = cv2.VideoCapture(video_path)
    success, image = vidcap.read()
    while success:
        convert_image_ascii(np_img=get_np_img(
            image), ratio=ratio, printout=True)
        success, image = vidcap.read()


print_video(0, 2)
