from ultralytics import YOLO

# Load your YOLOv8 model. replace file_path 
model_path = r"file_path"
model = YOLO(model_path)

# Path to test image. replace file_path 
image_path = r"file_path\frame.jpg"

# Run prediction
results = model(image_path)

# Print raw detection results for debugging
print("Detection Results:")
for det in results[0].boxes.data.tolist():  # Iterate through detections
    x1, y1, x2, y2, conf, cls = det
    print(f"Bounding Box: ({x1}, {y1}, {x2}, {y2}), Confidence: {conf}, Class: {cls}")
    
    # Display the image with detections
results[0].plot()


