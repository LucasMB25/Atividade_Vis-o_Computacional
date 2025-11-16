import cv2

frame = cv2.imread("frame_teste.jpeg")

ix, iy = 200, 150
fx, fy = 400, 300

cv2.rectangle(frame, (ix, iy), (fx, fy), (0,255,0), 2)

cv2.imshow("ROI desenhada", frame)
cv2.waitKey(0)
