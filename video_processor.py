
import cv2
import time


class VideoProcessor:

    def __init__(self, detector):
        self.detector = detector

    def process_video(self, input_path, output_path):

        cap = cv2.VideoCapture(input_path)

        if not cap.isOpened():
            raise RuntimeError(f"Could not open video: {input_path}")

        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        if fps <= 0:
            fps = 25.0

        writer = cv2.VideoWriter(
            output_path,
            cv2.VideoWriter_fourcc(*"mp4v"),
            fps,
            (width, height)
        )

        if not writer.isOpened():
            cap.release()
            raise RuntimeError("Could not create output video.")

        frame_count = 0
        total_faces = 0
        start_time = time.time()

        print(f"Video resolution: {width}x{height}")
        print(f"FPS: {fps}")
        print(f"Total frames: {total_frames}")

        try:
            while True:

                ret, frame = cap.read()

                if not ret:
                    break

                faces = self.detector.detect_faces(frame)

                frame, face_count = self.detector.draw_faces(
                    frame, faces
                )

                writer.write(frame)

                frame_count += 1
                total_faces += face_count

                if frame_count % 30 == 0:
                    print(
                        f"Processed {frame_count}/{total_frames} "
                        f"frames | Faces: {face_count}"
                    )

        finally:
            cap.release()
            writer.release()

        elapsed = time.time() - start_time

        print("\nProcessing completed.")
        print(f"Frames processed: {frame_count}")
        print(f"Face detections: {total_faces}")
        print(f"Time taken: {elapsed:.2f} seconds")
        print(f"Output saved at: {output_path}")
