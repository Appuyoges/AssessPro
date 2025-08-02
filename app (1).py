from flask import Flask, Response, render_template
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import cv2
import mediapipe as mp
import numpy as np

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

mp_face_mesh = mp.solutions.face_mesh

HEAD_MOVE_THRESHOLD = 30
HEAD_TILT_THRESHOLD = 30
EYE_BLINK_CALIBRATION_FRAMES = 50

STATE_CENTER = "center"
STATE_LEFT = "left"
STATE_RIGHT = "right"
STATE_UP = "up"
STATE_DOWN = "down"
current_state = STATE_CENTER

LEFT_EYE_LANDMARKS = [362, 385, 387, 263, 373, 380]
RIGHT_EYE_LANDMARKS = [33, 160, 158, 133, 153, 144]


def calculate_ear(eye_landmarks, frame_width, frame_height):
    eye_points = [(int(landmark.x * frame_width), int(landmark.y * frame_height)) for landmark in eye_landmarks]
    vertical_1 = np.linalg.norm(np.array(eye_points[1]) - np.array(eye_points[5]))
    vertical_2 = np.linalg.norm(np.array(eye_points[2]) - np.array(eye_points[4]))
    horizontal = np.linalg.norm(np.array(eye_points[0]) - np.array(eye_points[3]))
    return (vertical_1 + vertical_2) / (2.0 * horizontal)


def get_head_state(nose_landmark, frame_width, frame_height):
    nose_x = nose_landmark.x * frame_width
    nose_y = nose_landmark.y * frame_height
    center_x = frame_width // 2
    center_y = frame_height // 2

    if nose_x < center_x - HEAD_MOVE_THRESHOLD:
        return STATE_LEFT
    elif nose_x > center_x + HEAD_MOVE_THRESHOLD:
        return STATE_RIGHT
    elif nose_y < center_y - HEAD_TILT_THRESHOLD:
        return STATE_UP
    elif nose_y > center_y + HEAD_TILT_THRESHOLD:
        return STATE_DOWN
    else:
        return STATE_CENTER


def detect_blink(ear, baseline_ear, blink_threshold):
    return ear < blink_threshold


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')


def generate_frames():
    cap = cv2.VideoCapture(0)
    print("Webcam connected") # Added
    with mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as face_mesh:
        calibration_phase = True
        baseline_ear = None
        blink_threshold = None
        ear_values = []

        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error getting webcam frame") # Added
                break
            print("Got a frame") # Added
            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_mesh.process(rgb_frame)

            if results.multi_face_landmarks:
                for face_landmarks in results.multi_face_landmarks:
                    left_eye = [face_landmarks.landmark[i] for i in LEFT_EYE_LANDMARKS]
                    right_eye = [face_landmarks.landmark[i] for i in RIGHT_EYE_LANDMARKS]
                    nose = face_landmarks.landmark[1]

                    left_ear = calculate_ear(left_eye, w, h)
                    right_ear = calculate_ear(right_eye, w, h)
                    avg_ear = (left_ear + right_ear) / 2.0

                    if calibration_phase:
                        ear_values.append(avg_ear)
                        if len(ear_values) >= EYE_BLINK_CALIBRATION_FRAMES:
                            baseline_ear = np.mean(ear_values)
                            blink_threshold = baseline_ear * 0.75
                            calibration_phase = False
                            print(f"Calibration complete. Baseline EAR: {baseline_ear:.2f}, Blink Threshold: {blink_threshold:.2f}")
                    else:
                        head_state = get_head_state(nose, w, h)
                        print("head state:", head_state) # Added

                        if head_state == STATE_LEFT and current_state == STATE_CENTER:
                            emit('update', {'action': 'Previous Question'}, broadcast=True)
                            print("emitted event:", 'Previous Question') # Added
                            current_state = STATE_LEFT
                        elif head_state == STATE_RIGHT and current_state == STATE_CENTER:
                            emit('update', {'action': 'Next Question'}, broadcast=True)
                            print("emitted event:", 'Next Question') # Added
                            current_state = STATE_RIGHT
                        elif head_state == STATE_UP and current_state == STATE_CENTER:
                            emit('update', {'action': 'Option Up'}, broadcast=True)
                            print("emitted event:", 'Option Up') # Added
                            current_state = STATE_UP
                        elif head_state == STATE_DOWN and current_state == STATE_CENTER:
                            emit('update', {'action': 'Option Down'}, broadcast=True)
                            print("emitted event:", 'Option Down') # Added
                            current_state = STATE_DOWN
                        elif head_state == STATE_CENTER and current_state in [STATE_LEFT, STATE_RIGHT, STATE_UP, STATE_DOWN]:
                            current_state = STATE_CENTER

                        is_blinking = detect_blink(avg_ear, baseline_ear, blink_threshold)
                        if is_blinking:
                            emit('update', {'action': 'Option Selected'}, broadcast=True)
                            print("emitted event:", 'Option Selected') # Added


            ret, buffer = cv2.imencode('.jpg', frame)
            if not ret:
                print("Error encoding the frame")
                break

            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    cap.release()


if __name__ == "__main__":
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)