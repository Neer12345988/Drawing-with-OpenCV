import cv2
from random import randint

img = cv2.imread("pikachu.png")

clr = (randint(0, 255), randint(0, 255), randint(0, 255))
start_point = (10, 10)
end_point = (600, 500)
thickness = -1

rectangle_img = cv2.rectangle(img, start_point, end_point, clr, thickness)
cv2.imshow("Randomised rectangle", rectangle_img)
cv2.waitKey(0)
cv2.destroyAllWindows()