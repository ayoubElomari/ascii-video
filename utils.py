import cv2
import numpy as np

# Global variables
ASCII_CODE = " .;coPO?@●"

OUTPUT_RESOLUTION = (50, 50)

# Image to numpy


def get_np_img(img):
    return np.uint8(img)

# Image Manipulation


def Canny_edge_detect(np_img, show=False, threshold=100):
    # Canny Edge Detection
    edges = cv2.Canny(image=np_img, threshold1=threshold,
                      threshold2=threshold)  # Canny Edge Detection

    if show:
        # Display Canny Edge Detection Image
        cv2.imshow(show, edges)

    return get_np_img(edges)


def grayscale_img(np_img, show=False):
    img_gray = np_img
    if len(np_img.shape) >= 3:
        img_gray = cv2.cvtColor(np_img, cv2.COLOR_BGR2GRAY)

    if show:
        cv2.imshow(show, img_gray)
    return get_np_img(img_gray)


def median_blur(np_img, show=False, blur_intensity=25):
    blurred_img = cv2.medianBlur(np_img, blur_intensity)

    kernel = np.ones((3, 3), np.uint8)
    erosion = cv2.erode(blurred_img, kernel, iterations=1)
    median_blur = cv2.dilate(erosion, kernel, iterations=1)

    if show:
        cv2.imshow(show, median_blur)
    return get_np_img(median_blur)


def gaussian_blur(np_img, show=False, rate=3):
    if not rate % 2:
        rate += 1
    blured_img = cv2.GaussianBlur(
        np_img, (rate, rate), sigmaX=0, sigmaY=0)

    if show:
        cv2.imshow(show, blured_img)
    return get_np_img(blured_img)


def resize_image(np_img, new_size, show=False):
    resized_image = cv2.resize(np_img, new_size)

    if show:
        cv2.imshow(show, resized_image)
    return get_np_img(resized_image)


def edge_detect(np_img, show=False):
    # Grayscale image
    img_grayscaled = grayscale_img(np_img)

    # Blur the image for better edge detection
    img_blur = gaussian_blur(img_grayscaled)

    # Combined X and Y Sobel Edge Detection
    sobelxy = cv2.Sobel(src=img_blur, ddepth=cv2.CV_64F, dx=1, dy=1, ksize=5)
    sobelxy = get_np_img(sobelxy)

    # Blur the X and Y sobel edge detection result
    sobelxy_blur = gaussian_blur(sobelxy)

    # Median Blur
    sobelxy_media_blur = median_blur(sobelxy_blur)

    # Canny Edge Detection
    edges = Canny_edge_detect(sobelxy_media_blur)

    if show:
        cv2.imshow(show, edges)

    return get_np_img(edges)

# Conversion to ASCII


def replacer(s, newstring, index, nofail=False):
    if s[index] == "\n":
        return s
    # raise an error if index is outside of the string
    if not nofail and index not in range(len(s)):
        raise ValueError("index outside given string")

    # if not erroring, but the index is still not in the correct range..
    if index < 0:  # add it to the beginning
        return newstring + s
    if index > len(s):  # add it to the end
        return s + newstring

    # insert the new string between "slices" of the original
    return s[:index] + newstring + s[index + 1:]


def img_to_ascii(np_img, ratio):
    img_gray = grayscale_img(np_img)
    final_string = ""

    img_dimensions = img_gray.shape
    for row in range(img_dimensions[0]):
        for col in range(img_dimensions[1]):
            ascii_code_index = round(
                (img_gray[row][col]/255)*(len(ASCII_CODE)-1))
            final_string += ASCII_CODE[ascii_code_index]*ratio

            if (col+1) % img_dimensions[1] == 0 and row+1 != img_dimensions[0]:
                final_string += "\n"

    return final_string


def overlap_strings(str1, str2):
    # Only works for a binary string as str2
    for i1 in range(len(str1)):
        if str2[i1] != " ":
            str1 = replacer(str1, str2[i1], i1)
    return str1

# Not used / Not Working


def edges_to_ASCII(np_img, original_img_ascii, brightness_threshold=180, output_ratio=2):
    """ 
    Turn the image gotten from the edge_detect function into ASCII

    :param np_img: the numpy image 
    :param str original_img_ascii: the ASCII string of the original image
    :param int brightness_threshold: at what brightness level (1-255) a pixel is taken into account
    :param int output_ratio: the ratio of the final output
    :return: The ASCII string for the edges
    :rtype: str
     """
    img_dimensions = np_img.shape

    # Looping through each pixel
    for row in range(img_dimensions[0]):
        for col in range(img_dimensions[1]):
            # Looping through the pixels right around each pixel
            for i in range(-1, 1):
                for e in range(-1, 1):
                    if i == 0 and e == 0:
                        continue

                    try:
                        # Taking a pixel around the center pixel and picking an "ASCII edge character" depending on its position relative to the center pixel
                        pixel_around = np_img[row+i][col+e]
                        if pixel_around > brightness_threshold:
                            ascii_edge_idx = 0
                            if i*e > 0:
                                ascii_edge_idx = 3
                            elif i*e < 0:
                                ascii_edge_idx = 2
                            elif e == 0:
                                ascii_edge_idx = 1

                            # Finding the position, in the "ascii_img_string", of the pixel where there's an edge in the original image
                            final_string_char_idx = (img_dimensions[1]*output_ratio*(
                                row-1))+(output_ratio*(col-1)+1)

                            # Changing the character in the "ascii_img_string" to an edge character
                            """ original_img_ascii = replacer(
                                original_img_ascii, ASCII_CODE_EDGES[ascii_edge_idx], final_string_char_idx) """
                    except:
                        continue
    return original_img_ascii


def normalize_img(np_img, brightness_threshold=180, show=False):
    normalized_image = cv2.normalize(
        np_img, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX)

    if show:
        cv2.imshow(show, normalized_image)
    return get_np_img(normalized_image)


def get_binary_img(np_img, threshold=150, show=False):
    _, binary_image = cv2.threshold(
        np_img, 255-threshold, 255, cv2.THRESH_BINARY)

    if show:
        cv2.imshow(show, binary_image)
    return binary_image


def denoise_img(np_img, strength=50, show=False):
    denoised = cv2.fastNlMeansDenoising(np_img, None, strength, 7, 21)

    if show:
        cv2.imshow(show, denoised)
    return get_np_img(denoised)


def scale_img(np_img, scale_factor, show=False):
    # Scale down the image using nearest-neighbor interpolation
    width = int(np_img.shape[1] * scale_factor)
    height = int(np_img.shape[0] * scale_factor)
    dim = (width, height)

    # Resize the image
    resized_image = cv2.resize(np_img, dim, interpolation=cv2.INTER_NEAREST)

    # Optional: Apply morphological operations to restore details
    kernel = np.ones((3, 3), np.uint8)  # You can adjust the kernel size
    resized_image = cv2.morphologyEx(resized_image, cv2.MORPH_CLOSE, kernel)

    if show:
        cv2.imshow(show, resized_image)
    return resized_image


# Dev


def showImage(np_img, window_name="SHOWING AN IMAAAGE"):
    resize_image(np_img, (800, 800), window_name)
    await_key()


def await_key(kill_all_windows=True):
    cv2.waitKey(0)
    if kill_all_windows:
        cv2.destroyAllWindows()
