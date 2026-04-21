import cv2
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Smart City Analyzer LIVE!"

# --- 1. Road Logic (Jo tumhara pehle se work kar raha hai) ---
def analyze_road(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    score = (np.sum(edges > 0) / edges.size) * 100
    status = "Critical: Road Broken" if score > 8 else "Warning: Minor Potholes" if score > 4 else "Safe: Good Condition"
    return status, float(round(score, 2))

# --- 2. UPDATED Smart Parking Logic (Color Variance Detection) ---
def analyze_parking(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Analyze the overall color variance
    _, var = cv2.meanStdDev(gray)
    variance_score = var[0][0] # variance score
    
    # Thresholding based on brightness variation (Adjust 45 if needed)
    # Low variation -> Empty, High variation -> Cars present
    if variance_score > 45: 
        return "Parking Status: Full", "Occupancy detected. Level 2 or Block B has spaces."
    else:
        return "Parking Status: Available", "Empty slots found! Slots A1, A2, and A3 are free."

# --- 3. Smart House Logic ---
def analyze_house(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    avg_brightness = np.mean(gray)
    
    # Night/Day mode based on brightness
    if avg_brightness < 80:
        return "Night Mode Active", "Smart Lights ON. Security System Armed."
    else:
        return "Day Mode Active", "Energy Saving Mode: Smart Lights OFF."

@app.route('/detect', methods=['POST'])
def detect():
    try:
        category = request.form.get('category', 'road').lower()
        file = request.files['image']
        nparr = np.frombuffer(file.read(), np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if category == 'parking':
            status, analysis = analyze_parking(img)
            return jsonify({"category": "Parking", "status": status, "analysis": analysis, "location": "Sector 17, Chandigarh"})
        
        elif category == 'house':
            status, analysis = analyze_house(img)
            return jsonify({"category": "House", "status": status, "analysis": analysis})
            
        else: # Default Road
            status, score = analyze_road(img)
            return jsonify({"category": "Road", "status": status, "score": score, "recommendation": "Fix cracks if damage score is high."})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000, debug=True)