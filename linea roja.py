import cv2
import mediapipe as mp
import numpy as np

# Inicializar el módulo de MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

# Capturar video desde la cámara
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    height, width, _ = frame.shape

    # Procesar la imagen para detectar la postura
    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(image_rgb)

    # Dibujar una línea vertical roja en el centro de la pantalla
    center_x = width // 2  # Coordenada X del centro
    cv2.line(frame, (center_x, 0), (center_x, height), (0, 0, 255), 2)  # Línea roja

    if results.pose_landmarks:
        # Obtener las coordenadas de los hombros y caderas
        x_left_shoulder = int(results.pose_landmarks.landmark[11].x * width)
        y_left_shoulder = int(results.pose_landmarks.landmark[11].y * height)

        x_right_shoulder = int(results.pose_landmarks.landmark[12].x * width)
        y_right_shoulder = int(results.pose_landmarks.landmark[12].y * height)

        x_left_hip = int(results.pose_landmarks.landmark[23].x * width)
        y_left_hip = int(results.pose_landmarks.landmark[23].y * height)

        x_right_hip = int(results.pose_landmarks.landmark[24].x * width)
        y_right_hip = int(results.pose_landmarks.landmark[24].y * height)

        # Dibujar los marcadores en la imagen original
        cv2.circle(frame, (x_left_shoulder, y_left_shoulder), 5, (0, 255, 0), -1)  # Hombro izquierdo en verde
        cv2.circle(frame, (x_right_shoulder, y_right_shoulder), 5, (0, 255, 0), -1)  # Hombro derecho en verde
        cv2.circle(frame, (x_left_hip, y_left_hip), 5, (255, 0, 0), -1)  # Cadera izquierda en azul
        cv2.circle(frame, (x_right_hip, y_right_hip), 5, (255, 0, 0), -1)  # Cadera derecha en azul

    # Mostrar el fotograma con los marcadores y la línea
    cv2.imshow("Pose Estimation with Line", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()