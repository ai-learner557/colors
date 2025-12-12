import cv2
import matplotlib.pyplot as plt

image=cv2.imread('flower.webp')
img_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(img_rgb)
plt.title('Image in RGB format')
plt.show()


gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray,cmap='gray')
plt.title('Image in Grayscale format')
plt.show()

cropped_img=image[50:200,100:300]
cropped_img_rgb=cv2.cvtColor(cropped_img,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_img_rgb)
plt.title('Cropped Image')
plt.show()