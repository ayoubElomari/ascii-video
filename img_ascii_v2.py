from statistics import mean
from utils import *
import cv2


def convert_image_ascii(img_path="", np_img=[], ratio=2, printout=False, enable_edge_detection=True):
    ratio = round(ratio)

    # Checking if an image is passed in
    if not (img_path or len(np_img)):
        raise Exception("No image is passed in!")

    # Load image
    if img_path:
        source_img = cv2.imread(img_path)
    else:
        source_img = np_img

    # Scaling down the image
    img_resized = resize_image(source_img, OUTPUT_RESOLUTION)

    # Turn the rest of the image into ASCII
    img_in_ascii = img_to_ascii(img_resized, ratio)

    if enable_edge_detection:
        # Run edge detection
        edges = Canny_edge_detect(img_resized, threshold=50)

        # Turning the edges into ASCII
        edges_in_ascii = img_to_ascii(edges, ratio)

        # Merging the two ascii results
        merged_strings = overlap_strings(img_in_ascii, edges_in_ascii)

        # Printing out the results
        if printout:
            print(merged_strings)
            print("\n")

        return merged_strings

    # Printing out the results
    if printout:
        print(img_in_ascii)
        print("\n")
    return img_in_ascii


if __name__ == "__main__":
    convert_image_ascii(input("img path: "), ratio=1, printout=1)
