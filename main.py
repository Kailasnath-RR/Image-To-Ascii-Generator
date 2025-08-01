from PIL import Image,ImageEnhance
import numpy as np
path=input("Enter the path of the image:")
ASCII_CHARSET = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]
new_width=100 ##Optimized for terminal output

def resize_image(im):
    width,height=im.size
    aspect_ratio=height/width
    new_height=int(new_width*aspect_ratio)
    resized_image=im.resize((new_width,new_height))
    return resized_image

def grayscaling(im_object):
    gray = im_object.convert("L")
    return gray

def image_data_to_ascii(grayscaled_object):
    im_d=grayscaled_object.getdata() #storing pixel data 
    ascii="".join([ASCII_CHARSET[pixel//25]for pixel in im_d]) #matching each ascii char to respective grayscaled pixel
    return ascii
def main(path):
    try:
        im=Image.open(path)
    except:
        print("Couldnt open the file.(path is probably invalid?)")
    pixel_to_ascii=image_data_to_ascii(grayscaling(resize_image(im)))
    pixel_count=len(pixel_to_ascii)
    ascii_new="\n".join([pixel_to_ascii[i:i+new_width]for i in range(0,pixel_count,new_width)]) #this line of code extracts pixels upto the width of the image and then adds a new line to it thereby formating the image 
    print(ascii_new)
        

main(path)