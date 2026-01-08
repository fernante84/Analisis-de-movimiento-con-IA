import cv2
import mediapipe as mp
import numpy as np
from math import acos, degrees

'''calcula el ángulo de flexión de rodilla y tobillo en dinámica'''

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose
cap = cv2.VideoCapture(0)
up = False
down = False
#count = 0
with mp_pose.Pose(
     static_image_mode=False) as pose:
     while True:
          ret, frame = cap.read()
          if ret == False:
               break
          #frame = cv2.flip(frame, 1)
          height, width, _ = frame.shape
          frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
          results = pose.process(frame_rgb)
          if results.pose_landmarks is not None:
               #rodilla derecha
               xr1 = int(results.pose_landmarks.landmark[24].x * width)
               yr1 = int(results.pose_landmarks.landmark[24].y * height)
               xr2 = int(results.pose_landmarks.landmark[26].x * width)
               yr2 = int(results.pose_landmarks.landmark[26].y * height)
               xr3 = int(results.pose_landmarks.landmark[28].x * width)
               yr3 = int(results.pose_landmarks.landmark[28].y * height)
               pr1 = np.array([xr1, yr1])
               pr2 = np.array([xr2, yr2])
               pr3 = np.array([xr3, yr3])
               lr1 = np.linalg.norm(pr2 - pr3)
               lr2 = np.linalg.norm(pr1 - pr3)
               lr3 = np.linalg.norm(pr1 - pr2)
               
               #tobillo derecho 26 28 32
               xt1 = int(results.pose_landmarks.landmark[26].x * width)
               yt1 = int(results.pose_landmarks.landmark[26].y * height)
               xt2 = int(results.pose_landmarks.landmark[32].x * width)
               yt2 = int(results.pose_landmarks.landmark[32].y * height)
               xt3 = int(results.pose_landmarks.landmark[28].x * width)
               yt3 = int(results.pose_landmarks.landmark[28].y * height)
               pt1 = np.array([xt1, yt1])
               pt2 = np.array([xt2, yt2])
               pt3 = np.array([xt3, yt3])
               lt1 = np.linalg.norm(pt2 - pt3)
               lt2 = np.linalg.norm(pt1 - pt3)
               lt3 = np.linalg.norm(pt1 - pt2)
               # Calcular el ángulo
               angler = degrees(acos((lr1**2 + lr3**2 - lr2**2) / (2 * lr1 * lr3)))
               anglet = degrees(acos((lt1**2 + lt3**2 - lt2**2) / (2 * lt1 * lt3)))
               '''if angle >= 160:
                    up = True
               if up == True and down == False and angle <= 70:
                    down = True
               if up == True and down == True and angle >= 160:
                    count += 1
                    up = False
                    down = False'''
               #print("count: ", count)
               # Visualización rodilla
               aux_imager = np.zeros(frame.shape, np.uint8)
              # cv2.line(aux_imager, (xr1, yr1), (xr2, yr2), (255, 255, 0), 20)
               #cv2.line(aux_imager, (xr2, yr2), (xr3, yr3), (255, 255, 0), 20)
               #cv2.line(aux_imager, (xr1, yr1), (xr3, yr3), (255, 255, 0), 5)
               contoursr = np.array([[xr1, yr1], [xr2, yr2], [xr3, yr3]])
               cv2.fillPoly(aux_imager, pts=[contoursr], color=(128, 0, 250))
               outputr = cv2.addWeighted(frame, 1, aux_imager, 0.8, 0)
               cv2.circle(outputr, (xr1, yr1), 6, (0, 255, 255), 4)
               cv2.circle(outputr, (xr2, yr2), 6, (128, 0, 250), 4)
               cv2.circle(outputr, (xr3, yr3), 6, (255, 191, 0), 4)
               cv2.rectangle(outputr, (0, 0), (60, 60), (255, 255, 0), -1)
               cv2.putText(outputr, str(int(angler)), (xr2 + 30, yr2), 1, 1.5, (128, 0, 250), 2)
               #cv2.putText(output, str(angle), (10, 50), 1, 3.5, (128, 0, 250), 2)
              # cv2.imshow("output", outputr)
               # Visualización tobillo
               aux_imaget = np.zeros(frame.shape, np.uint8)
               #cv2.line(aux_imaget, (xt1, yt1), (xt2, yt2), (255, 255, 0), 20)
               #cv2.line(aux_imaget, (xt2, yt2), (xt3, yt3), (255, 255, 0), 20)
               #cv2.line(aux_imaget, (xt1, yt1), (xt3, yt3), (255, 255, 0), 5)
               contourst = np.array([[xt1, yt1], [xt2, yt2], [xt3, yt3]])
               cv2.fillPoly(aux_imaget, pts=[contourst], color=(128, 0, 250))
               outputt = cv2.addWeighted(frame, 1, aux_imaget, 0.8, 0)
               cv2.circle(outputt, (xt1, yt1), 6, (0, 255, 255), 4)
               cv2.circle(outputt, (xt2, yt2), 6, (128, 0, 250), 4)
               cv2.circle(outputt, (xt3, yt3), 6, (255, 191, 0), 4)
               cv2.rectangle(outputt, (0, 0), (60, 60), (255, 255, 0), -1)
               cv2.putText(outputt, str(int(anglet)), (xt2 + 30, yt2), 1, 1.5, (128, 0, 250), 2)
               #cv2.putText(output, str(angle), (10, 50), 1, 3.5, (128, 0, 250), 2)
               cv2.imshow("output", outputr)
               #cv2.imshow("output", outputt)
               
          cv2.imshow("Frame", frame)
          if cv2.waitKey(1) & 0xFF == 27:
               break
cap.release()
cv2.destroyAllWindows()