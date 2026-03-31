import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

cap = cv2.VideoCapture(0)

def is_focused(landmarks):
    left_eye = landmarks[33]
    right_eye = landmarks[263]
    
    # simple heuristic
    if abs(left_eye.x - right_eye.x) < 0.1:
        return True
    return False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    status = "No Face"

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            if is_focused(face_landmarks.landmark):
                status = "Focused"
                color = (0,255,0)
            else:
                status = "Distracted"
                color = (0,0,255)

    cv2.putText(frame, status, (30,50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("FocusGuard", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()