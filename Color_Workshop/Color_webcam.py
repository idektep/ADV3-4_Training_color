import cv2
import numpy as np

# เปิดกล้อง
cap = cv2.VideoCapture(1)  # เปลี่ยนเป็น 1 หรือ 2 ถ้ามีกล้องหลายตัว

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # ----- สีแดง (Hue: 0-10 และ 160-180) -----
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    mask_red1 = cv2.inRange(hsv, lower_red1, upper_red1)

    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])
    mask_red2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask_red = cv2.bitwise_or(mask_red1, mask_red2)

    # ----- สีเขียว -----


    # ----- สีน้ำเงิน -----
 
    # ----- สีเหลือง -----


    # ----- แยกสี -----
    result_red = cv2.bitwise_and(frame, frame, mask=mask_red)
    result_green = cv2.bitwise_and(frame, frame, mask=mask_green)
    result_blue = cv2.bitwise_and(frame, frame, mask=mask_blue)
    result_yellow = cv2.bitwise_and(frame, frame, mask=mask_yellow)

    # ----- แสดงผล -----
    cv2.imshow("Original", frame)
    cv2.imshow("Red", result_red)
    
    # cv2.imshow("Green", result_green)
    # cv2.imshow("Blue", result_blue)
    # cv2.imshow("Yellow", result_yellow)

    # ออกจากลูปเมื่อกดปุ่ม 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ปิดกล้องและหน้าต่างทั้งหมด
cap.release()
cv2.destroyAllWindows()
