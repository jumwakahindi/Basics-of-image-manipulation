import cv2
import matplotlib.pyplot as plt #displaying the image
#load the image
image=cv2.imread("image.png")
#convert to RGB to display using matplotlib
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.show()
#convert to grayscale
gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray_image,cmap="gray")
plt.title("Grayscale image")
plt.show()
#crop the image
cropped_image=image[100:300,200:400]
cropped_rgb=cv2.cvtColor(cropped_image,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("cropped RGB image")
plt.show()