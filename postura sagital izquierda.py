import cv2
import mediapipe as mp
import numpy as np
from math import acos, degrees
import tkinter as tk

# Inicializar MediaPipe fuera de las funciones para que esté disponible globalmente
mp_pose = mp.solutions.pose

# Función para iniciar la captura de video
def start_capture(option):
    cap = cv2.VideoCapture(1)

    with mp_pose.Pose(static_image_mode=False) as pose:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            height, width, _ = frame.shape
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(frame_rgb)

            if results.pose_landmarks is not None:
                # Aquí puedes ajustar los índices según el miembro seleccionado
                if option == "Izquierdo":
                    # Ajustar índices para el miembro izquierdo
                    xc0, yc0 = int(results.pose_landmarks.landmark[11].x * width), int(results.pose_landmarks.landmark[0].y * height)  # Nariz
                    xh1, yh1 = int(results.pose_landmarks.landmark[11].x * width), int(results.pose_landmarks.landmark[11].y * height)  # hombro izquierda
                    xr1, yr1 = int(results.pose_landmarks.landmark[23].x * width), int(results.pose_landmarks.landmark[23].y * height)  # Cadera izquierda
                    xr2, yr2 = int(results.pose_landmarks.landmark[25].x * width), int(results.pose_landmarks.landmark[25].y * height)  # Rodilla izquierda
                    xr3, yr3 = int(results.pose_landmarks.landmark[27].x * width), int(results.pose_landmarks.landmark[27].y * height)  # Tobillo izquierdo
                    xt1, yt1 = int(results.pose_landmarks.landmark[25].x * width), int(results.pose_landmarks.landmark[25].y * height)  # Rodilla izquierda
                    xt2, yt2 = int(results.pose_landmarks.landmark[27].x * width), int(results.pose_landmarks.landmark[27].y * height)  # Punta Pie izquierda
                    xt3, yt3 = int(results.pose_landmarks.landmark[29].x * width), int(results.pose_landmarks.landmark[29].y * height)  # talon izquierda
            
                if option == "Derecho":
                    # Miembro derecho
                    xc0, yc0 = int(results.pose_landmarks.landmark[0].x * width), int(results.pose_landmarks.landmark[0].y * height)  # Nariz
                    xh1, yh1 = int(results.pose_landmarks.landmark[12].x * width), int(results.pose_landmarks.landmark[12].y * height)  # Cadera izquierda                    
                    xr1, yr1 = int(results.pose_landmarks.landmark[24].x * width), int(results.pose_landmarks.landmark[24].y * height)  # Cadera derecha
                    xr2, yr2 = int(results.pose_landmarks.landmark[26].x * width), int(results.pose_landmarks.landmark[26].y * height)  # Rodilla derecha
                    xr3, yr3 = int(results.pose_landmarks.landmark[28].x * width), int(results.pose_landmarks.landmark[28].y * height)  # Tobillo derecho
                    xt1, yt1 = int(results.pose_landmarks.landmark[26].x * width), int(results.pose_landmarks.landmark[26].y * height)  # Rodilla izquierda
                    xt2, yt2 = int(results.pose_landmarks.landmark[32].x * width), int(results.pose_landmarks.landmark[32].y * height)  # Punta Pie izquierda
                    xt3, yt3 = int(results.pose_landmarks.landmark[30].x * width), int(results.pose_landmarks.landmark[30].y * height)  # talon izquierda
        
                #Rodilla
                pr1 = np.array([xr1, yr1])
                pr2 = np.array([xr2, yr2])
                pr3 = np.array([xr3, yr3])
                lr1 = np.linalg.norm(pr2 - pr3)
                lr2 = np.linalg.norm(pr1 - pr3)
                lr3 = np.linalg.norm(pr1 - pr2)
                
                #tobillo
                pt1 = np.array([xt1, yt1])
                pt2 = np.array([xt2, yt2])
                pt3 = np.array([xt3, yt3])
                lt1 = np.linalg.norm(pt2 - pt3)
                lt2 = np.linalg.norm(pt1 - pt2)
                lt3 = np.linalg.norm(pt1 - pt3)
                
                # Calcular el ángulo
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
                
                output_combined = cv2.addWeighted(frame, 1, aux_imager, 0.8, 0)

                #dibujar circulos para hombro y cabeza 
                cv2.circle(output_combined, (xc0, yc0), 6, (0, 255, 255), 3) #nariz
                cv2.circle(output_combined, (xh1, yh1), 6, (0, 255, 255), 3) #hombro izq
                cv2.line(output_combined, (xh1, yh1), (xr1, yr1), (255, 255, 0), 2) #linea entre hombro y cadera izq
                cv2.line(output_combined, (xc0, yc0), (xh1, yh1), (255, 255, 0), 2) #linea entre nariz y hombro izq
                #cv2.circle(output_combined, (xr1, yr1), 6, (0, 255, 255), 3) #hombro der
                
                # Dibujar círculos y texto para rodilla
                cv2.circle(output_combined, (xr1, yr1), 6, (0, 255, 255), 3)
                cv2.circle(output_combined, (xr2, yr2), 6, (128, 0, 250), 3)
                #cv2.circle(output_combined, (xr3, yr3), 6, (255, 191, 0), 2)
                cv2.line(output_combined, (xr1, yr1), (xr2, yr2), (255, 255, 0), 2) #linea entre cadera y rodilla
                
                # Dibujar círculos y texto para tobillo
                cv2.circle(output_combined, (xt1, yt1), 6, (0, 255, 255), 2)
                cv2.circle(output_combined, (xt2, yt2), 6, (128, 0, 250), 2)
                cv2.circle(output_combined, (xt3, yt3), 6, (255, 191, 0), 2)
                cv2.line(output_combined, (xt1, yt1), (xt3, yt3), (255, 255, 0), 2) #linea entre rodilla talon
                cv2.line(output_combined, (xt3, yt3), (xt2, yt2), (255, 255, 0), 2) #linea entre talon punta pie
                #cv2.line(output_combined, (xt1, yt1), (xt2, yt2), (255, 255, 0), 2) #linea entre rodilla punta pie
                
                # Crear un recuadro en la parte superior izquierda
                cv2.rectangle(output_combined, (10 ,10), (250 ,100), (255 ,255 ,255) , -1) # Fondo blanco

                # Agregar texto del ángulo en el recuadro
                cv2.putText(output_combined , f'Angulo rodilla:{int(angler)}' , (15 ,30) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0 ,0 ,0) , 2) # Texto negro
                cv2.putText(output_combined , f'Angulo Tobillo:{int(anglet)}' , (15 ,70) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0 ,0 ,0) , 2) # Texto negro
                
                # Mostrar la imagen combinada
                cv2.imshow("Output", output_combined)

            if cv2.waitKey(1) & 0xFF == 27:
               break

    cap.release()
    cv2.destroyAllWindows()

# Función para manejar la selección del usuario
def on_select(option):
    root.destroy()  # Cierra la ventana de selección
    start_capture(option)

# Crear ventana principal con tkinter
root = tk.Tk()
root.title("Selección de Miembro")

# Botones para seleccionar miembro izquierdo y derecho y postura
btn_left = tk.Button(root, text="Miembro Izquierdo", command=lambda: on_select("Izquierdo"))
btn_left.pack(pady=10)

btn_right = tk.Button(root, text="Miembro Derecho", command=lambda: on_select("Derecho"))
btn_right.pack(pady=10)

btn_posture = tk.Button(root, text="Postura", command=lambda: on_select("Postura"))
btn_posture.pack(pady=10)

# Iniciar la interfaz gráfica
root.mainloop()
        