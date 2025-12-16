from flask import Flask, request, send_file, jsonify, render_template
from flask_cors import CORS
from ultralytics import YOLO
from PIL import Image
import os
import io
import base64

app = Flask(__name__)
CORS(app, expose_headers=["Helmet-Count", "Content-Type"])

# Load YOLO model
model_path = os.path.join("runs", "best.pt")
print("Looking for model at:", os.path.abspath(model_path))
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model not found at {model_path}. Please ensure the model file exists.")
model = YOLO(model_path)
print("Model loaded successfully!")

# Serve frontend
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/detect", methods=["POST"])
def detect():
    try:
        if "image" not in request.files:
            return jsonify({"error": "No image uploaded"}), 400

        file = request.files["image"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        # Read and process image
        img = Image.open(file.stream)
        img_rgb = img.convert("RGB")
        
        # Run detection
        results = model(img_rgb, save=True, project="runs", name="detect", exist_ok=True)
        result = results[0]
        
        # Extract detection information
        detections = []
        helmet_count = 0
        
        if result.boxes is not None:
            for box in result.boxes:
                cls = int(box.cls[0])
                conf = float(box.conf[0])
                class_name = model.names[cls]
                
                # Count helmets (assuming class 0 or specific class names contain "helmet")
                if "helmet" in class_name.lower() or cls == 0:
                    helmet_count += 1
                
                # Get bounding box coordinates
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                
                detections.append({
                    "class": class_name,
                    "confidence": round(conf * 100, 2),
                    "bbox": {
                        "x1": round(x1, 2),
                        "y1": round(y1, 2),
                        "x2": round(x2, 2),
                        "y2": round(y2, 2)
                    }
                })
        
        # Get annotated image
        annotated_img = result.plot()
        annotated_pil = Image.fromarray(annotated_img)
        
        # Convert to base64 for JSON response
        img_buffer = io.BytesIO()
        annotated_pil.save(img_buffer, format="JPEG")
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        
        # Return JSON with image and detection data
        return jsonify({
            "success": True,
            "image": f"data:image/jpeg;base64,{img_base64}",
            "detections": detections,
            "helmet_count": helmet_count,
            "total_detections": len(detections)
        })
        
    except Exception as e:
        print(f"Error in detection: {str(e)}")
        return jsonify({"error": f"Detection failed: {str(e)}"}), 500

@app.route("/detect_video", methods=["POST"])
def detect_video():
    """Endpoint for video file upload and detection"""
    try:
        if "video" not in request.files:
            return jsonify({"error": "No video uploaded"}), 400
        
        file = request.files["video"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400
        
        # Save uploaded video temporarily
        temp_path = os.path.join("runs", "temp_video.mp4")
        file.save(temp_path)
        
        # Process video
        results = model(temp_path, save=True, project="runs", name="detect_video", exist_ok=True)
        
        # Get output video path
        output_path = results[0].save_dir
        
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        return jsonify({
            "success": True,
            "message": "Video processed successfully",
            "output_path": output_path
        })
        
    except Exception as e:
        print(f"Error in video detection: {str(e)}")
        return jsonify({"error": f"Video detection failed: {str(e)}"}), 500

@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None
    })

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
