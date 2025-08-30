
import cv2
import numpy as np

# โหลดภาพ
img = cv2.imread('image.jpg')
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# ----- สีแดง (Hue: 0-10 และ 160-180) -----
lower_red1 = np.array([0, 100, 100])
upper_red1 = np.array([10, 255, 255])
mask_red1 = cv2.inRange(hsv, lower_red1, upper_red1)

lower_red2 = np.array([160, 100, 100])
upper_red2 = np.array([180, 255, 255])
mask_red2 = cv2.inRange(hsv, lower_red2, upper_red2)

mask_red = cv2.bitwise_or(mask_red1, mask_red2)



# ----- สีเขียว (Hue: 0-10 และ 160-180) -----

                         
                         
# ----- สีเขียว (Hue: 35-85) -----


# ----- สีน้ำเงิน (Hue: 100-130) -----


# ----- สีเหลือง (Hue: 15-30) -----



# ----- แยกสีออกจากภาพต้นฉบับ -----
result_red = cv2.bitwise_and(img, img, mask=mask_red)
result_green = cv2.bitwise_and(img, img, mask=mask_green)
result_blue = cv2.bitwise_and(img, img, mask=mask_blue)
result_yellow = cv2.bitwise_and(img, img, mask=mask_yellow)






# ----- แสดงผล -----
cv2.imshow("Original", img)
cv2.imshow("Red Area", result_red)
cv2.imshow("Green Area", result_green)
cv2.imshow("blue Area", result_blue)
cv2.imshow("yellow Area", result_yellow)
cv2.waitKey(0)
cv2.destroyAllWindows()

