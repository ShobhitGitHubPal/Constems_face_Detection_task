
import cv2


class FaceDetector:

    def __init__(self, model_path, score_threshold=0.80,
                 nms_threshold=0.30, top_k=5000):

        self.detector = cv2.FaceDetectorYN.create(
            model_path,
            "",
            (320, 320),
            score_threshold,
            nms_threshold,
            top_k
        )

    def detect_faces(self, frame):

        height, width = frame.shape[:2]
        self.detector.setInputSize((width, height))

        _, faces = self.detector.detect(frame)

        return faces

    def draw_faces(self, frame, faces):

        face_count = 0

        if faces is None:
            return frame, face_count

        for face in faces:

            x, y, w, h = map(int, face[:4])
            confidence = float(face[-1])

            x = max(0, x)
            y = max(0, y)

            x2 = min(frame.shape[1] - 1, x + w)
            y2 = min(frame.shape[0] - 1, y + h)

            cv2.rectangle(
                frame,
                (x, y),
                (x2, y2),
                (0, 255, 0),
                2
            )

            label = f"Face {confidence:.2f}"

            cv2.putText(
                frame,
                label,
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            face_count += 1

        return frame, face_count
