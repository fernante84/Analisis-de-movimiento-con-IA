import os
import cv2
import mediapipe as mp
import numpy as np
from math import acos, degrees
import tkinter as tk

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # Suprimir registros INFO y WARNING

# Inicializar MediaPipe
mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

def are_lines_parallel(p1, p2, p3, p4):
    slope1 = (p2[1] - p1[1]) / (p2[0] - p1[0]) if (p2[0] - p1[0]) != 0 else float('inf')
    slope2 = (p4[1] - p3[1]) / (p4[0] - p3[0]) if (p4[0] - p3[0]) != 0 else float('inf')
    return np.isclose(slope1, slope2, atol=0.1)

def start_capture(option):
    cap = cv2.VideoCapture(0)

    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                print("Error: No se pudo capturar el frame.")
                break
            
            height, width, _ = frame.shape
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(frame_rgb)

            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark

                if option == "Izquierdo":
                    try:
                        # Calcular ángulos para el miembro izquierdo
                        # Rodilla izquierda
                        xr1 = int(landmarks[23].x * width)
                        yr1 = int(landmarks[23].y * height)
                        xr2 = int(landmarks[25].x * width)
                        yr2 = int(landmarks[25].y * height)
                        xr3 = int(landmarks[27].x * width)
                        yr3 = int(landmarks[27].y * height)

                        # Cálculo del ángulo de la rodilla izquierda
                        pr1 = np.array([xr1, yr1])
                        pr2 = np.array([xr2, yr2])
                        pr3 = np.array([xr3, yr3])
                        lr1 = np.linalg.norm(pr2 - pr3)
                        lr2 = np.linalg.norm(pr1 - pr3)
                        lr3 = np.linalg.norm(pr1 - pr2)

                        angle_left_knee = degrees(acos((lr1**2 + lr3**2 - lr2**2) / (2 * lr1 * lr3)))

                        # Calcular ángulo del tobillo izquierdo
                        xt1 = int(landmarks[25].x * width)  # Rodilla izquierda
                        yt1 = int(landmarks[25].y * height)
                        xt2 = int(landmarks[27].x * width)  # Tobillo izquierdo
                        yt2 = int(landmarks[27].y * height)
                        xt3 = int(landmarks[29].x * width)  # Pie izquierdo (dedo gordo)
                        yt3 = int(landmarks[29].y * height)

                        pt1 = np.array([xt1, yt1])
                        pt2 = np.array([xt2, yt2])
                        pt3 = np.array([xt3, yt3])
                        lt1 = np.linalg.norm(pt2 - pt3)
                        lt2 = np.linalg.norm(pt1 - pt3)
                        lt3 = np.linalg.norm(pt1 - pt2)

                        angle_left_ankle = degrees(acos((lt1**2 + lt3**2 - lt2**2) / (2 * lt1 * lt3)))

                    except Exception as e:
                        print(f"Error al calcular los ángulos para el miembro izquierdo: {e}")
                    
                    # Visualización rodilla y tobillo izquierdos
                    aux_imager_left = np.zeros(frame.shape, np.uint8)
                    contours_left_knee = np.array([[xr1, yr1], [xr2, yr2], [xr3, yr3]])
                    cv2.fillPoly(aux_imager_left, pts=[contours_left_knee], color=(128, 0, 250))

                    output_combined_left = cv2.addWeighted(frame, 1, aux_imager_left, 0.8, 0)
                    
                    cv2.putText(output_combined_left , f'Ángulo Rodilla Izquierda: {int(angle_left_knee)} Grados' , (15 ,30) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0 ,0 ,0) , 2)
                    cv2.putText(output_combined_left , f'Ángulo Tobillo Izquierdo: {int(angle_left_ankle)} Grados' , (15 ,70) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0 ,0 ,0) , 2)

                    cv2.imshow("Output Izquierdo", output_combined_left)

                elif option == "Derecho":
                    try:
                        # Calcular ángulos para el miembro derecho
                        xr1 = int(landmarks[24].x * width)  # Cadera derecha
                        yr1 = int(landmarks[24].y * height)
                        xr2 = int(landmarks[26].x * width)  # Rodilla derecha
                        yr2 = int(landmarks[26].y * height)
                        xr3 = int(landmarks[28].x * width)  # Tobillo derecho
                        yr3 = int(landmarks[28].y * height)

                        pr1_right = np.array([xr1, yr1])
                        pr2_right = np.array([xr2, yr2])
                        pr3_right = np.array([xr3, yr3])
                        
                        lr1_right = np.linalg.norm(pr2_right - pr3_right)
                        lr2_right = np.linalg.norm(pr1_right - pr3_right)
                        lr3_right = np.linalg.norm(pr1_right - pr2_right)

                        angle_right_knee = degrees(acos((lr1_right**2 + lr3_right**2 - lr2_right**2) / (2 * lr1_right * lr3_right)))

                         # Medir ángulo de tobillo derecho
                        xt1_right = int(landmarks[26].x * width)  # Rodilla derecha
                        yt1_right= int(landmarks[26].y * height)
                        xt2_right= int(landmarks[28].x * width)  # Tobillo derecho
                        yt2_right= int(landmarks[28].y * height)
                        xt3_right= int(landmarks[30].x * width)  # Pie derecho (dedo gordo)
                        yt3_right= int(landmarks[30].y * height)

                        pt1_right= np.array([xt1_right, yt1_right])
                        pt2_right= np.array([xt2_right, yt2_right])
                        pt3_right= np.array([xt3_right, yt3_right])

                        lt1_r= np.linalg.norm(pt2_right- pt3_right)
                        lt2_r= np.linalg.norm(pt1_right- pt3_right)
                        lt3_r= np.linalg.norm(pt1_right- pt2_right)

                        angle_right_ankle= degrees(acos((lt1_r**2 + lt3_r**2 - lt2_r**2) / (lt1_r*lt3_r)))

                         # Visualización rodilla y tobillo derechos
                        aux_imager_right= np.zeros(frame.shape,np.uint8)
                        contours_right_knee= np.array([[xr1,yr1],[xr2,yr2],[xr3,yr3]])
                        cv2.fillPoly(aux_imager_right,pts=[contours_right_knee],color=(128,0,250))

                        output_combined_right= cv2.addWeighted(frame, 1 , aux_imager_right , 0.8 , 0)

                        cv2.putText(output_combined_right,f'Ángulo Rodilla Derecha: {int(angle_right_knee)} Grados',(15 ,30),cv2.FONT_HERSHEY_SIMPLEX , 0.8,(0 ,0 ,0),20 )
                        cv2.putText(output_combined_right,f'Ángulo Tobillo Derecho: {int(angle_right_ankle)} Grados',(15 ,70),cv2.FONT_HERSHEY_SIMPLEX , 0.8,(0 ,0 ,0),20 )

                        cv2.imshow("Output Derecho",output_combined_right)

                    except Exception as e:
                       print(f"Error al calcular los ángulos para el miembro derecho: {e}")

                elif option == "Postura":
                   # Verificación de simetría entre hombros y caderas
                   shoulder_left_coords_pixel= landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value]
                   shoulder_right_coords_pixel= landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value]
                   hip_left_coords_pixel= landmarks[mp_pose.PoseLandmark.LEFT_HIP.value]
                   hip_right_coords_pixel= landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value]

                   shoulder_left_coords_pixel= (int(shoulder_left_coords_pixel.x*width), int(shoulder_left_coords_pixel.y*height))
                   shoulder_right_coords_pixel= (int(shoulder_right_coords_pixel.x*width), int(shoulder_right_coords_pixel.y*height))
                   
                   hip_left_coords_pixel= (int(hip_left_coords_pixel.x*width), int(hip_left_coords_pixel.y*height))
                   hip_right_coords_pixel= (int(hip_right_coords_pixel.x*width), int(hip_right_coords_pixel.y*height))

                   parallel_posture= are_lines_parallel(
                       shoulder_left_coords_pixel,
                       shoulder_right_coords_pixel,
                       hip_left_coords_pixel,
                       hip_right_coords_pixel,
                   )

                   color_lines_posture= (0,255,0) if parallel_posture else (0,0,255)

                   cv2.line(frame,
                             shoulder_left_coords_pixel,
                             shoulder_right_coords_pixel,
                             color_lines_posture,
                             4)

                   cv2.line(frame,
                             hip_left_coords_pixel,
                             hip_right_coords_pixel,
                             color_lines_posture,
                             4)

                # Mostrar el resultado final para postura o los ángulos calculados.
                if option != "Postura":
                     continue

                cv2.imshow("MediaPipe Pose", frame)

            if cv2.waitKey(5) & 0xFF == 27:  
                break

    cap.release()
    cv2.destroyAllWindows()

# Función para manejar la selección del usuario
def on_select(option):
    root.destroy()  
    start_capture(option)

# Crear ventana principal con tkinter
root= tk.Tk()
root.title("Selección de Miembro")

# Botones para seleccionar miembro izquierdo y derecho y postura
btn_left= tk.Button(root,text="Miembro Izquierdo",command=lambda: on_select("Izquierdo"))
btn_left.pack(pady=10)

btn_right= tk.Button(root,text="Miembro Derecho",command=lambda: on_select("Derecho"))
btn_right.pack(pady=10)

btn_posture= tk.Button(root,text="Postura",command=lambda: on_select("Postura"))
btn_posture.pack(pady=10)

# Iniciar la interfaz gráfica
root.mainloop()