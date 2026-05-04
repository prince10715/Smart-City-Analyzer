## Cyber Physical Smart City device
🏙️ Smart City AI Dashboard
An AI-powered web application that analyzes urban infrastructure using computer vision. By uploading images, the system can detect traffic signal status, evaluate road damage, check parking availability, and automate home power modes.

🌟 Key Features
🚦 Smart Traffic Manager: Detects red/green signals and counts vehicles to determine congestion levels.

🅿️ Smart Parking Detector: Splits images into zones to identify empty parking blocks.

🛣️ Road Condition Monitor: Uses edge detection to find potholes and cracks, providing an "Impact Score."

🏠 Smart Home Power Hub: Analyzes light levels to switch between Day (Energy Saving) and Night (Security) modes.

🛠️ Tech Stack
Frontend: HTML5, CSS3 (Poppins Font), JavaScript (Fetch API).

Backend: Python, Flask (Web Framework).

AI/Computer Vision: OpenCV (cv2), NumPy.

Cross-Origin Support: Flask-CORS.

🚀 Getting Started
1. Prerequisites
Ensure you have Python 3.x installed. You will also need the following libraries:

Bash
pip install flask flask-cors opencv-python numpy
2. Running the Backend
Save the Python code as app.py.

Open your terminal/command prompt.

Run the server:

Bash
python app.py
The server will start at [http://127.0.0.1:8000](http://127.0.0.1:8000).

3. Running the Frontend
Save the HTML code as index.html.

Open index.html in any modern web browser (Chrome, Edge, Firefox).

📖 How to Use
Select a Category: Choose the service you want to test (e.g., Smart Traffic).

Upload an Image: Select a relevant photo from your computer.

Analyze: Click the "ANALYZE INFRASTRUCTURE" button.

View Results: The AI will process the image and display the status, scores, and recommendations instantly.

🔍 How the "AI" Works (Simple Logic)
Roads: It looks for "sharp edges." Lots of messy edges usually mean cracks or potholes.

Parking: It checks for "visual variance." A flat, consistent color usually means an empty spot; a lot of detail usually means a car is present.

Traffic: It scans the top half of the image for specific color ranges (Red vs. Green) and counts distinct shapes to estimate car volume.
House: It calculates the average brightness. If the image is dark, it triggers Night Mode.

<img width="480" height="414" alt="Screenshot 2026-04-23 061501" src="https://github.com/user-attachments/assets/783c7965-f258-42fc-8357-d3a93b371b39" />
<img width="468" height="402" alt="Screenshot 2026-04-22 002058" src="https://github.com/user-attachments/assets/c38492a1-ca89-4ec7-a312-8058e7dbc905" />
<img width="472" height="406" alt="Screenshot 2026-04-22 002039" src="https://github.com/user-attachments/assets/b348a129-33a3-49ba-b823-ffb8b263ed89" />
<img width="468" height="410" alt="Screenshot 2026-04-22 002025" src="https://github.com/user-attachments/assets/ac0f1510-5150-4050-a996-63a38d47742c" />
<img width="463" height="403" alt="Screenshot 2026-04-22 002003" src="https://github.com/user-attachments/assets/9875b0cf-4b61-4547-8cdf-e1c6941c8660" />
<img width="475" height="414" alt="Screenshot 2026-04-22 001941" src="https://github.com/user-attachments/assets/77c1bd58-be80-4885-9596-3524541b00cf" />
