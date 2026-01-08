import cv2
import mediapipe as mp
import numpy as np

'''El software detecta la simetría entre hombros y caderas, cuando el poligono está en 
verde se encuentran en paralelo las líneas de cadera y hombro y cuando están en rojo
no lo están. El paciente se debe colocar parado herguido de frente a la cámara, a 2.50 metros de distancia'''  
# Inicializar MediaPipe
mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

# Configuración de la captura de video
cap = cv2.VideoCapture(0)

def are_lines_parallel(p1, p2, p3, p4):
    """Determina si dos líneas son paralelas."""
    # Calcular la pendiente de cada línea
    # (y2 - y1) / (x2 - x1)
    slope1 = (p2[1] - p1[1]) / (p2[0] - p1[0]) if (p2[0] - p1[0]) != 0 else float('inf')
    slope2 = (p4[1] - p3[1]) / (p4[0] - p3[0]) if (p4[0] - p3[0]) != 0 else float('inf')

    # Comparar las pendientes
    return np.isclose(slope1, slope2, atol=0.1)

with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        # Convertir la imagen a RGB
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        
        # Procesar la imagen y obtener resultados
        results = pose.process(image)
        
        # Volver a convertir a BGR para dibujar
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # Verificar si se detectaron puntos de referencia
        if results.pose_landmarks:
            # Dibujar los puntos de referencia de hombros y caderas
            shoulder_left = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_SHOULDER]
            shoulder_right = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_SHOULDER]
            hip_left = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_HIP]
            hip_right = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP]

            # Obtener las coordenadas en píxeles
            h, w, _ = image.shape
            shoulder_left_coords = (int(shoulder_left.x * w), int(shoulder_left.y * h))
            shoulder_right_coords = (int(shoulder_right.x * w), int(shoulder_right.y * h))
            hip_left_coords = (int(hip_left.x * w), int(hip_left.y * h))
            hip_right_coords = (int(hip_right.x * w), int(hip_right.y * h))

            # Dibujar los puntos de hombros y caderas en negro
            cv2.circle(image, shoulder_left_coords, 5, (0, 0, 0), -1)  # Hombro izquierdo - negro
            cv2.circle(image, shoulder_right_coords, 5, (0, 0, 0), -1)  # Hombro derecho - negro
            cv2.circle(image, hip_left_coords, 5, (0, 0, 0), -1)  # Cadera izquierda - negro
            cv2.circle(image, hip_right_coords, 5, (0, 0, 0), -1)  # Cadera derecha - negro

            # Determinar si las líneas son paralelas
            parallel = are_lines_parallel(shoulder_left_coords, shoulder_right_coords,
                                           hip_left_coords, hip_right_coords)

            color_lines = (0, 0, 255) if not parallel else (0, 255, 0)  # Celeste si no son paralelas; magenta si lo son

            # Dibujar líneas entre los hombros y entre las caderas en el color correspondiente
            cv2.line(image, shoulder_left_coords, shoulder_right_coords, color_lines, 2)  # Línea entre hombros 
            cv2.line(image, hip_left_coords, hip_right_coords, color_lines, 2)  # Línea entre caderas 
            cv2.line(image, hip_right_coords, shoulder_right_coords, color_lines, 2)  # Línea entre cadera der y hombro der 
            cv2.line(image, hip_left_coords, shoulder_left_coords, color_lines, 2)  # Línea entre cadera izq y hombro izq 

        # Mostrar la imagen con los puntos y líneas dibujados
        cv2.imshow('MediaPipe Pose', image)

        if cv2.waitKey(5) & 0xFF == 27:  # Presiona 'Esc' para salir
            break

cap.release()
cv2.destroyAllWindows()