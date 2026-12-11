# Face Detection and Localization in Video

# Face Detection and Localization Task

## Candidate Information

- **Name:** Shobhit Pal
- **Email:** palshobhit318@gmail.com
- **Company:** Constems AI Systems Pvt. Ltd.
- **Task:** Face Detection and Localization in Video
- **Implementation:** Python, OpenCV, YuNet (ONNX)
- **Development Environment:** Visual Studio Code

---


## Project Overview

This project detects and localizes human faces in a video and highlights them using bounding boxes.

The input video is processed frame by frame. A pretrained YuNet face detection model is used to identify faces in each frame. Bounding boxes and confidence scores are drawn around detected faces, and the processed frames are saved as an output video.

The implementation uses OpenCV and a pretrained ONNX model without additional model training.

## Features

- Video input and frame-by-frame processing
- Face detection using a pretrained YuNet model
- Face localization using bounding boxes
- Confidence score display for detected faces
- Processed video generation
- Modular and maintainable code structure

## Project Structure

```text
constems_face_Detection_task/
│
├── main.py
├── config.py
├── face_detector.py
├── video_processor.py
├── requirements.txt
├── README.md
│
├── input_video/
│   └── input_video.mp4
│
├── models/
│   └── face_detection_yunet_2023mar.onnx
│
└── output/
    └── result_face_detection.mp4
```

## Technologies Used

- Python 3.10
- OpenCV
- NumPy
- YuNet Face Detection Model
- ONNX

## Approach

### 1. Video Input

The input video is loaded using OpenCV's `VideoCapture`. Video properties such as frame dimensions, FPS, and total frame count are retrieved.

### 2. Face Detection

A pretrained YuNet face detection model is loaded using OpenCV's `FaceDetectorYN` API.

Each video frame is passed to the detector, which returns the detected face coordinates and confidence scores.

### 3. Face Localization

For every detected face, the model provides bounding box coordinates.

The bounding boxes are drawn on the corresponding video frame using OpenCV. Confidence scores are displayed to indicate the detector's confidence in each prediction.

### 4. Video Generation

The processed frames are written to an output video using OpenCV's `VideoWriter`.

The output video retains the original frame dimensions and FPS.

## Installation

Python 3.10 or a compatible Python environment is recommended.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Model Setup

Download the pretrained YuNet face detection ONNX model from the OpenCV Zoo repository:

https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet

Place the downloaded model in the project root directory.

Ensure the model filename matches the path configured in `config.py`.

## Execution

Place the input video inside the `input_video` directory.

Update the input video path in `config.py` if the filename is different.

Run the project:

```bash
python main.py
```

After processing, the detected faces and bounding boxes will be available in:

```text
output/result_face_detection.mp4
```

## Assignment Questions

### Q1. Which library and model are used for video processing and face localization?

OpenCV is used for video processing, frame extraction, drawing bounding boxes, and generating the output video.

A pretrained YuNet face detection model in ONNX format is used for face localization. It provides face bounding box coordinates and confidence scores for detected faces.

### Q2. How could the solution be improved with more time, resources, and data?

The current solution uses a pretrained face detector without custom training.

With additional time and resources, the solution could be improved by:

- Evaluating different face detection models such as RetinaFace and SCRFD.
- Testing performance on different lighting conditions, face orientations, and occlusions.
- Fine-tuning or training a model on a domain-specific dataset.
- Applying tracking algorithms to maintain consistent face identities across frames.
- Optimizing inference using GPU acceleration or ONNX Runtime.
- Measuring detection accuracy, processing speed, and performance on challenging video sequences.

These improvements could help achieve better detection accuracy, robustness, and processing efficiency.

### Q3. What are real-life applications of object detection and localization? Provide a project statement.

Object detection and localization are widely used in:

- Video surveillance and security systems
- Industrial safety monitoring
- Autonomous vehicles
- Retail analytics
- Smart attendance systems
- Medical image analysis
- Traffic monitoring

**Project Statement:**

Develop an automated video-based industrial safety monitoring system that detects workers and hazardous equipment in real time, localizes them using bounding boxes, and generates alerts when unsafe proximity or restricted-zone violations are detected.

The system can help improve workplace safety and reduce the risk of industrial accidents.

### Q4. Briefly explain the ResNet architecture.

ResNet (Residual Network) is a deep convolutional neural network architecture that uses residual connections, also known as skip connections.

In a traditional deep neural network, increasing the number of layers can lead to vanishing gradients and degradation of training performance.

ResNet addresses this problem by allowing information to bypass one or more layers through shortcut connections.

A residual block learns a residual function:

`F(x) + x`

where `x` is the original input and `F(x)` represents the transformation learned by the stacked layers.

This structure helps gradients propagate more effectively and enables the training of deeper networks.

ResNet is widely used in image classification, object detection, and other computer vision applications.


## Assignment Questions & Answers

### Q1. What is the video processing library and localization model you used?

I used **OpenCV** for video processing and the **YuNet face detection model** for face localization.

OpenCV is used to read the input video frame by frame, process each frame, draw bounding boxes around detected faces, and save the final output video.

YuNet is a pretrained face detection model provided by OpenCV Zoo. It detects faces and returns their bounding box coordinates along with confidence scores. I used these coordinates to draw green bounding boxes around the detected faces.

I used the pretrained ONNX model, so there was no need to train a model from scratch.

### Q2. If given enough resources, time or data, what better approach might you have implemented?

With more time and resources, I would try a few improvements to make the detection more reliable, especially in difficult video conditions.

- I would test other face detection models such as RetinaFace or SCRFD and compare their results with YuNet.
- I would collect more face images with different lighting conditions, angles, distances, and partially covered faces. This could help in fine-tuning a model for the target video conditions.
- I would add a face tracking method so that detected faces can be followed across consecutive frames. This could reduce repeated detection work and make the output more consistent.
- I would also evaluate the models based on detection accuracy and processing speed to find a good balance between performance and real-time processing.

For this task, I used YuNet because it is lightweight and was suitable for implementing face detection on the given video.

### Q3. Explain some real-life use cases of Object Detection or Localization. If you have a project using these, also explain its problem statement.

Object detection and localization are used in many real-life applications. Some common examples are:

- **Industrial Safety:** Detecting workers near dangerous machines and checking whether they are following safety rules.
- **Traffic Monitoring:** Detecting vehicles, pedestrians, and traffic violations.
- **Retail:** Detecting products on shelves and monitoring stock availability.
- **Surveillance:** Detecting people or suspicious activities in camera footage.
- **Healthcare:** Detecting specific objects or abnormalities in medical images.

**Related Project – AutoVision Alert (Industrial Safety System)**

I have also worked on an industrial safety project called AutoVision Alert using YOLOv8 and OpenCV.

The main problem was to identify workers entering restricted machine areas and detect unsafe situations around industrial machines. We used object detection to identify people and safety-related objects, along with a defined machine boundary to check worker movement.

When a person entered a restricted area, the system generated an alert to help the concerned team take action.

This project helped me understand how object detection and localization can be used beyond simple image detection in practical industrial environments.

### Q4. Explain briefly the model architecture of ResNet.

ResNet stands for **Residual Network**. It is a deep convolutional neural network architecture commonly used for image recognition and computer vision tasks.

The main idea behind ResNet is the use of **skip connections**, also called residual connections.

In a normal neural network, information passes through each layer one after another. When the network becomes very deep, training can become difficult because of the vanishing gradient problem.

ResNet solves this problem by allowing the input of a block to skip some layers and get added directly to the output of that block.

In simple terms:

- The input image first passes through convolution and pooling layers.
- Then it goes through multiple residual blocks.
- Each residual block contains convolution layers and a skip connection.
- The skip connection adds the original input to the output of the convolution layers.
- Finally, the network uses fully connected layers and a classification layer to produce the result.

This architecture makes it easier to train deeper networks. Some popular versions are ResNet-18, ResNet-34, ResNet-50, and ResNet-101.

ResNet is mainly used for image classification and is also used as a backbone in different object detection and computer vision models.


## References

- OpenCV Documentation: https://docs.opencv.org/
- OpenCV Zoo: https://github.com/opencv/opencv_zoo
- YuNet Face Detection Model: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- ResNet Paper: https://arxiv.org/abs/1512.03385

## Notes

This project uses a pretrained face detection model. No custom model training or fine-tuning was performed as part of the current implementation.
