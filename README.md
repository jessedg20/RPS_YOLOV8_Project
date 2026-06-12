# RPS YOLOv8 Project ✊✋✌️

A computer vision-based **Rock Paper Scissors game** built using
**YOLOv8 object detection**.\
The project uses a webcam to detect the player's hand gesture in real
time and compares it against an AI-generated move to determine the
winner.

## Project Overview

This project combines **Artificial Intelligence, Computer Vision, and
Game Development** by using a trained YOLOv8 model to recognize three
hand gestures:

-   ✊ Rock
-   ✋ Paper
-   ✌️ Scissor

The detected gesture is processed by the game logic, while the AI
randomly selects its own move. The system then displays the result and
keeps track of the score.

## Features

-   Real-time hand gesture detection using YOLOv8
-   Webcam-based gameplay
-   AI opponent with randomized moves
-   Automatic win/lose/draw calculation
-   Score tracking system
-   Graphical user interface using Tkinter
-   Detection confidence and area filtering for better accuracy

## Technologies Used

-   Python
-   YOLOv8 (Ultralytics)
-   OpenCV
-   Tkinter
-   Pillow (PIL)
-   NumPy

## Project Structure

    RPS_YOLOV8_Project/
    │
    ├── main.py              # Main application
    ├── test.py              # Testing version of the application
    ├── imgtest.py           # YOLO model image testing script
    │
    ├── yolov8n.pt           # YOLOv8 model file
    │
    ├── actions_ai/          # AI move images
    │   ├── Rock.png
    │   ├── Paper.png
    │   └── Scissor.png
    │
    ├── weights/             # Trained model weights
    │
    └── .gitignore

## Installation

Clone this repository:

``` bash
git clone https://github.com/yourusername/RPS_YOLOV8_Project.git
```

Navigate to the project folder:

``` bash
cd RPS_YOLOV8_Project
```

Install the required dependencies:

``` bash
pip install ultralytics opencv-python pillow numpy
```

## Running the Project

Start the game by running:

``` bash
python main.py
```

Make sure your webcam is connected and available.

## How It Works

1.  The webcam captures the player's hand gesture.
2.  YOLOv8 analyzes the image and identifies the gesture.
3.  The detected gesture is converted into a Rock Paper Scissors move.
4.  The AI generates a random move.
5.  The game compares both moves and displays the result.

## Notes

-   Update the model path inside the Python files before running the
    project.
-   Ensure the YOLO weights file is correctly placed.
-   A trained YOLO model is required for accurate gesture detection.

## Purpose

This project was created as an academic project to demonstrate the
application of deep learning and computer vision in an interactive
real-time system.
