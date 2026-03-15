import cv2
import numpy as np #mathematical operations
import matplotlib.pyplot as plt
image=cv2.imread("image.png")
#convert to rgb
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
#rotate the image by 45
(h,w)=image_rgb.shape[:2]
center=(w//2,h//2)
d=cv2.getRotationMatrix2D(center,45,1.0)
rotated=cv2.warpAffine(image_rgb,d,(h,w))
plt.imshow(rotated)
plt.title("Rotated image")
plt.show()
