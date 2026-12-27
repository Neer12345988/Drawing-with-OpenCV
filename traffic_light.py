import cv2

img = cv2.imread("pikachu.png")

start_point = (0, 0)
end_point = (1000, 1000)
clr = (255, 255, 255)
thickness = -1

blank_img = cv2.rectangle(img, start_point, end_point, clr, thickness)

start_point = (375, 125)
end_point = (625, 625)
clr = (0, 0, 0)
thickness = -1

black_img = cv2.rectangle(blank_img, start_point, end_point, clr, thickness)

clr = (0, 0, 255)
thickness = -1
centre_coordinates = (500, 205)
radius = 75

red_img = cv2.circle(black_img, centre_coordinates, radius, clr, thickness)

clr = (0, 133, 252)
thickness = -1
centre_coordinates = (500, 375)
radius = 75

amber_img = cv2.circle(red_img, centre_coordinates, radius, clr, thickness)

clr = (0, 255, 0)
thickness = -1
centre_coordinates = (500, 545)
radius = 75

green_img = cv2.circle(amber_img, centre_coordinates, radius, clr, thickness)
cv2.imshow("Traffic light", black_img)
cv2.waitKey(0)

cv2.destroyAllWindows()