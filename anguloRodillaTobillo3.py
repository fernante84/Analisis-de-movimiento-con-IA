import cv2
import mediapipe as mp
import numpy as np
from math import acos, degrees

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose
cap = cv2.VideoCapture(0)

with mp_pose.Pose(static_image_mode=False) as pose:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        height, width, _ = frame.shape
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(frame_rgb)

        if results.pose_landmarks is not None:
            # Rodilla derecha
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

            # Tobillo derecho
            xt1 = int(results.pose_landmarks.landmark[26].x * width)
            yt1 = int(results.pose_landmarks.landmark[26].y * height)
            xt2 = int(results.pose_landmarks.landmark[32].x * width)
            yt2 = int(results.pose_landmarks.landmark[32].y * height)
            xt3 = int(results.pose_landmarks.landmark[30].x * width)
            yt3 = int(results.pose_landmarks.landmark[30].y * height)

            pt1 = np.array([xt1, yt1])
            pt2 = np.array([xt2, yt2])
            pt3 = np.array([xt3, yt3])
            lt1 = np.linalg.norm(pt2 - pt3)
            lt2 = np.linalg.norm(pt1 - pt2)
            lt3 = np.linalg.norm(pt1 - pt3)

            # Calcular el ángulo acos(b2+c2-a2)/(2b.c)
            angler = degrees(acos((lr1**2 + lr3**2 - lr2**2) / (2 * lr1 * lr3)))
            anglet = degrees(acos((lt1**2 + lt3**2 - lt2**2) / (2 * lt1 * lt3)))

            # Visualización rodilla
            aux_imager = np.zeros(frame.shape, np.uint8)
            contoursr = np.array([[xr1, yr1], [xr2, yr2], [xr3, yr3]])
            #cv2.fillPoly(aux_imager, pts=[contoursr], color=(128, 0, 250))
            
            # Visualización tobillo
            aux_imaget = np.zeros(frame.shape, np.uint8)
            contourst = np.array([[xt1, yt1], [xt2, yt2], [xt3, yt3]])
            #cv2.fillPoly(aux_imaget, pts=[contourst], color=(128, 0, 250))

            # Combinar imágenes
            output_combined = cv2.addWeighted(frame, 1, aux_imager + aux_imaget, 0.8, 0)

            # Dibujar círculos y texto para rodilla
            cv2.circle(output_combined, (xr1, yr1), 6, (0, 255, 255), 4)
            cv2.circle(output_combined, (xr2, yr2), 6, (128, 0, 250), 4)
            #cv2.circle(output_combined, (xr3, yr3), 6, (255, 191, 0), 4)
            cv2.line(output_combined, (xr1, yr1), (xr2, yr2), (255, 255, 0), 2) #linea entre cadera y rodilla
            #cv2.line(output_combined, (xr3, yr3), (xr2, yr2), (255, 255, 0), 2) #linea entre 
            #cv2.line(output_combined, (xr1, yr1), (xr2, yr2), (255, 255, 0), 2) #linea entre 

            # Dibujar círculos y texto para tobillo
            cv2.circle(output_combined, (xt1, yt1), 6, (0, 255, 255), 2)
            cv2.circle(output_combined, (xt2, yt2), 6, (128, 0, 250), 2)
            cv2.circle(output_combined, (xt3, yt3), 6, (255, 191, 0), 2)
            cv2.line(output_combined, (xt1, yt1), (xt3, yt3), (255, 255, 0), 2) #linea entre rodilla talon
            cv2.line(output_combined, (xt3, yt3), (xt2, yt2), (255, 255, 0), 2) #linea entre talon punta pie
            #cv2.line(output_combined, (xt1, yt1), (xt2, yt2), (255, 255, 0), 2) #linea entre rodilla punta pie

            # Crear un recuadro en la parte superior izquierda
            cv2.rectangle(output_combined, (10 ,10), (250 ,80), (255 ,255 ,255) , -1) # Fondo blanco

            # Agregar texto de los ángulos en el recuadro
            cv2.putText(output_combined , f'Angulo Rodilla:{int(angler)}' , (15 ,30) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0 ,0 ,0) , 1) # Texto negro
            cv2.putText(output_combined , f'Angulo Tobillo:{int(anglet)}' , (15 ,70) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0 ,0 ,0) , 1) # Texto negro

            # Mostrar la imagen combinada
            cv2.imshow("Output", output_combined)

        if cv2.waitKey(1) & 0xFF == 27:
           break

cap.release()
cv2.destroyAllWindows()