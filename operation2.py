import cv2 

image = cv2.imread("spiderman.png")
gray_image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("gray image", gray_image)
cv2.waitKey(0)

image = cv2.imread("spiderman.png")
hsv_image = cv2.cvtColor(image,cv2.COLOR_BGR2HSV)
cv2.imwrite("spider_hsv.png",hsv_image)
cv2.imshow("hsv image", hsv_image)
cv2.waitKey(0)

image = cv2.imread("spiderman.png")
edges = cv2.Canny(image, 100,200)
cv2.imwrite("spider_edges.png",edges)
cv2.imshow("edges image", edges)
cv2.waitKey(0)