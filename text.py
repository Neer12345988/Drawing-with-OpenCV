import cv2
from random import randint

img = cv2.imread("pikachu.png")

font = cv2.FONT_HERSHEY_TRIPLEX
pos = (0, 500)
font_size = 25
clr = (randint(0, 255), randint(500, 255), randint(0, 255))
thickness = randint(5, 20)

text_img = cv2.putText(img, "CENSORED", pos, font, font_size, clr, thickness, cv2.LINE_AA)
cv2.imshow("Stop looking here", text_img)
cv2.waitKey(0)
cv2.destroyAllWindows()