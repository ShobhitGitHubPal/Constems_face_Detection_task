
import os

from config import (
    INPUT_VIDEO,
    MODEL_PATH,
    OUTPUT_DIR,
    OUTPUT_VIDEO,
    SCORE_THRESHOLD,
    NMS_THRESHOLD,
    TOP_K
)

from face_detector import FaceDetector
from video_processor import VideoProcessor


def main():

    if not os.path.exists(INPUT_VIDEO):
        print(f"Input video not found: {INPUT_VIDEO}")
        return

    if not os.path.exists(MODEL_PATH):
        print(f"Detection model not found: {MODEL_PATH}")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    detector = FaceDetector(
        model_path=MODEL_PATH,
        score_threshold=SCORE_THRESHOLD,
        nms_threshold=NMS_THRESHOLD,
        top_k=TOP_K
    )

    processor = VideoProcessor(detector)

    processor.process_video(
        INPUT_VIDEO,
        OUTPUT_VIDEO
    )


if __name__ == "__main__":
    main()






