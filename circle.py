import cv2
from random import randint

img = cv2.imread("pikachu.png")

clr = (randint(0, 255), randint(0, 255), randint(0, 255))
radius = 200
thickness = -1
centre_coordinates = (400, 300)

circle_img = cv2.circle(img, centre_coordinates, radius, clr, thickness)
cv2.imshow("Randomised Circle", circle_img)
cv2.waitKey(0)
cv2.destroyAllWindows()