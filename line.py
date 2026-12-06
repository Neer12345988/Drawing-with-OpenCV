import cv2
from random import randint

img = cv2.imread("pikachu.png")

clr = (randint(0, 255), randint(0, 255), randint(0, 255))
start_point = (randint(0, 10), randint(0, 10))
end_point = (randint(100, 1000), randint(100, 1000))
thickness = randint(5, 20)

line_img = cv2.line(img, start_point, end_point, clr, thickness)
cv2.imshow("Very random line", line_img)
cv2.waitKey(0)
cv2.destroyAllWindows()