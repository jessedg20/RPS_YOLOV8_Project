import random
import cv2
from ultralytics import YOLO
import tkinter as tk
from tkinter import Label, Frame
from PIL import Image, ImageTk
import os
import time
import numpy as np

# Load the YOLOv8 model. replace file_path.
model_path = r"file_path\best.pt"
model = YOLO(model_path)

# Define game logic
def get_game_result(user_move, computer_move):
    if user_move == computer_move:
        return "Draw"
    elif (user_move == "rock" and computer_move == "scissor") or \
         (user_move == "paper" and computer_move == "rock") or \
         (user_move == "scissor" and computer_move == "paper"):
        return "You Win!"
    else:
        return "You Lose!"

# Map class indices to gestures
class_to_gesture = {5: "rock", 6: "paper", 7: "scissor"}

# Define folder path for AI action images 
actions_ai_folder = r"file_path"

# Confidence and size thresholds
CONFIDENCE_THRESHOLD = 0.6  # Lowered from 0.7 to be more sensitive
MIN_DETECTION_AREA = 5000   # Minimum pixel area to consider a valid detection
MAX_DETECTION_AREA = 100000 # Maximum pixel area to avoid false positives

# Initialize scoring
user_score = 0
ai_score = 0

# Countdown and game state variables
COUNTDOWN_TIME = 3
is_countdown_active = False
countdown_start_time = 0
current_countdown = 0
user_move = "Unknown"
computer_move = ""
detection_cooldown = 0
DETECTION_COOLDOWN_TIME = 30  # frames to wait between detections

# Function to update scores
def update_scores(result):
    global user_score, ai_score
    if result == "You Win!":
        user_score += 1
    elif result == "You Lose!":
        ai_score += 1

# Function to safely load AI move image
def load_ai_move_image(move):
    try:
        # Print debug information about image path
        ai_move_img_path = os.path.join(actions_ai_folder, f"{move}.png")
        print(f"Attempting to load image: {ai_move_img_path}")
        
        # Check if file exists
        if not os.path.exists(ai_move_img_path):
            print(f"Image file not found: {ai_move_img_path}")
            return None
        
        # Open and resize image
        ai_image = Image.open(ai_move_img_path)
        ai_image = ai_image.resize((250, 250))  # Consistent sizing
        return ImageTk.PhotoImage(ai_image)
    except Exception as e:
        print(f"Error loading AI move image for {move}: {e}")
        return None

# Function to reset the game
def reset_game():
    global user_score, ai_score, is_countdown_active, user_move, computer_move, detection_cooldown
    user_score = 0
    ai_score = 0
    is_countdown_active = False
    user_move = "Unknown"
    computer_move = ""
    detection_cooldown = 0
    result_label.config(text="Game reset. Make your move!")
    user_score_label.config(text=f"Player: {user_score}", foreground="yellow")
    ai_score_label.config(text=f"AI: {ai_score}", foreground="white")
    countdown_label.config(text="")
    ai_move_image_label.config(image='')  # Clear AI move image

# Open webcam
cap = cv2.VideoCapture(0)

# GUI setup
root = tk.Tk()
root.title("Rock-Paper-Scissors AI Game")
root.geometry("1600x700")
root.configure(background='#0A2342')  # Dark blue background

# Main frame to organize layout
main_frame = Frame(root, background='#0A2342')
main_frame.pack(expand=True, fill='both', padx=20, pady=20)

# Top frame for reset button and scores
top_frame = Frame(main_frame, background='#0A2342')
top_frame.pack(side="top", fill='x', pady=(0, 10))

# Reset Button with styled appearance
reset_button = tk.Button(top_frame, 
                         text="Reset Game", 
                         command=reset_game, 
                         font=("Arial", 14, "bold"),
                         background='#FFD700',  # Yellow button
                         foreground='#0A2342',   # Dark blue text
                         activebackground='#FFC300',  # Slightly different yellow when clicked
                         relief=tk.RAISED,
                         padx=10,
                         pady=5)
reset_button.pack(side="left", padx=(0, 20))

# Score Frame (next to reset button)
score_frame = Frame(top_frame, background='#0A2342')
score_frame.pack(side="left")

# Score Labels
user_score_label = Label(score_frame, 
                         text=f"Player: {user_score}", 
                         font=("Arial", 14, "bold"), 
                         foreground="yellow", 
                         background='#0A2342')
user_score_label.pack(side="left", padx=(0, 10))

ai_score_label = Label(score_frame, 
                       text=f"AI: {ai_score}", 
                       font=("Arial", 14, "bold"), 
                       foreground="white", 
                       background='#0A2342')
ai_score_label.pack(side="left")

# Main content frame
content_frame = Frame(main_frame, background='#0A2342')
content_frame.pack(side="top", expand=True, fill='both')

# Webcam frame
webcam_frame = Frame(content_frame, background='#0A2342')
webcam_frame.pack(side="left", expand=True, fill='both', padx=10)

# Webcam label
webcam_label = Label(webcam_frame, background='#0A2342')
webcam_label.pack(expand=True, fill='both')

# Right side frame for game info and AI move
right_frame = Frame(content_frame, background='#0A2342')
right_frame.pack(side="right", expand=True, fill='both', padx=10)

# Game Title Label 
game_title_label = Label(right_frame, 
                         text="Rock Paper Scissor Game", 
                         font=("Arial", 24, "bold"), 
                         foreground="#FFD700", 
                         background='#0A2342')
game_title_label.pack(side="top", pady=(0, 10))

# Countdown Label
countdown_label = Label(right_frame, 
                        text="", 
                        font=("Arial", 36, "bold"), 
                        foreground="white", 
                        background='#0A2342')
countdown_label.pack(side="top", pady=10)

# AI Move Display Frame
ai_move_frame = Frame(right_frame, background='#0A2342')
ai_move_frame.pack(side="top", pady=10)

# AI Move Label
ai_move_title = Label(ai_move_frame, text="AI Move", font=("Arial", 16, "bold"), foreground="#FFD700", background='#0A2342')
ai_move_title.pack(side="top")

# AI Move Image Label
ai_move_image_label = Label(ai_move_frame, background='#0A2342')
ai_move_image_label.pack(side="top", pady=10)

# Game Result Label
result_label = Label(right_frame, text="Make your move!", 
                     font=("Arial", 16, "bold"), 
                     foreground="white", 
                     background='#0A2342')
result_label.pack(side="top", pady=10)

# Global variable to store AI move image
ai_move_image = None

# Process video frames and game logic
def update_frame():
    global user_score, ai_score, is_countdown_active, countdown_start_time, current_countdown, user_move, computer_move, ai_move_image, detection_cooldown

    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        root.after(10, update_frame)
        return

    # Decrement detection cooldown
    if detection_cooldown > 0:
        detection_cooldown -= 1

    # Check countdown status
    current_time = time.time()
    if is_countdown_active:
        remaining_time = COUNTDOWN_TIME - int(current_time - countdown_start_time)
        
        if remaining_time > 0:
            # Continue showing video during countdown
            countdown_label.config(text=str(remaining_time))
            
            # Convert and display the frame during countdown
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(rgb_frame)
            imgtk = ImageTk.PhotoImage(image=img)
            webcam_label.imgtk = imgtk
            webcam_label.configure(image=imgtk)
            
            root.after(10, update_frame)
            return
        else:
            # Countdown finished, reset flag and clear countdown label
            is_countdown_active = False
            countdown_label.config(text="")

    # Preprocess frame: Convert to RGB (YOLO expects RGB images)
    input_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect gestures using YOLOv8 only when not in countdown and cooldown
    if not is_countdown_active and detection_cooldown == 0:
        user_move = "Unknown"
        results = model(input_frame)
        detections = results[0].boxes if results and len(results) > 0 else None

        if detections and detections.xyxy.shape[0] > 0:
            for det in detections.data.tolist():
                x1, y1, x2, y2, conf, cls = det

                # Calculate detection area
                detection_area = abs(x2 - x1) * abs(y2 - y1)

                # Check confidence and area thresholds
                if (conf > CONFIDENCE_THRESHOLD and 
                    MIN_DETECTION_AREA < detection_area < MAX_DETECTION_AREA):
                    label_idx = int(cls)
                    detected_move = class_to_gesture.get(label_idx, "Unknown")
                    
                    # Update user move
                    user_move = detected_move

                    # Generate computer move when a valid user move is detected
                    computer_move = random.choice(["rock", "paper", "scissor"])

                    # Update game result
                    result = get_game_result(user_move, computer_move)
                    result_label.config(text=f"Your Move: {user_move}\nAI Move: {computer_move}\nResult: {result}")
                    update_scores(result)
                    user_score_label.config(text=f"Player: {user_score}")
                    ai_score_label.config(text=f"AI: {ai_score}")

                    # Display AI move image
                    ai_move_image = load_ai_move_image(computer_move)
                    if ai_move_image:
                        ai_move_image_label.config(image=ai_move_image)
                    else:
                        ai_move_image_label.config(image='')  # Clear image if loading fails

                    # Start countdown and reset detection cooldown
                    is_countdown_active = True
                    detection_cooldown = DETECTION_COOLDOWN_TIME
                    countdown_start_time = current_time

                    # Draw bounding box and confidence
                    cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                    cv2.putText(frame, f"{user_move} ({conf:.2f})",
                                (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    break

    # Display the video frame in the GUI
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(rgb_frame)
    imgtk = ImageTk.PhotoImage(image=img)
    webcam_label.imgtk = imgtk
    webcam_label.configure(image=imgtk)

    # Schedule the next frame update
    root.after(10, update_frame)

# Start updating frames
update_frame()

# Start the GUI loop
root.mainloop()

# Release webcam when GUI closes
cap.release()