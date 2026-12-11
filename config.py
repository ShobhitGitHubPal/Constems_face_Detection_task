
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
print(BASE_DIR,'BASE_DIRBASE_DIRBASE_DIRBASE_DIR')
INPUT_VIDEO = os.path.join(BASE_DIR,"input_video", "test_video.mp4")
print(INPUT_VIDEO,'INPUT_VIDEOINPUT_VIDEO')
MODEL_PATH = os.path.join(BASE_DIR, "models", "face_detection_yunet_2023mar.onnx")

OUTPUT_DIR = os.path.join(BASE_DIR, "output")
OUTPUT_VIDEO = os.path.join(OUTPUT_DIR, "result_face_detection.mp4")

SCORE_THRESHOLD = 0.80
NMS_THRESHOLD = 0.30
TOP_K = 5000
