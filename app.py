from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from io import BytesIO
from PIL import Image

app = Flask(__name__)
CORS(app)

def analyze_skin_image(image_bytes):
    """
    Analyze skin image for lighting, tone evenness, and redness.
    Returns a dict with analysis results.
    """
    try:
        # Convert bytes to image
        image = Image.open(BytesIO(image_bytes))
        img_array = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Convert to HSV for better color analysis
        hsv = cv2.cvtColor(img_array, cv2.COLOR_BGR2HSV)
        
        # Determine lighting level (based on brightness/value channel)
        brightness = np.mean(hsv[:, :, 2])
        if brightness < 80:
            lighting = 'low'
        elif brightness > 200:
            lighting = 'bright'
        else:
            lighting = 'good'
        
        # Analyze redness (high red, low green/blue in HSV = hue 0-15 or 165-180)
        h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
        red_mask = ((h < 15) | (h > 165)) & (s > 100)
        red_ratio = np.sum(red_mask) / red_mask.size
        
        if red_ratio > 0.15:
            redness = 'elevated'
        elif red_ratio > 0.05:
            redness = 'moderate'
        else:
            redness = 'low'
        
        # Analyze tone evenness (standard deviation of brightness across image)
        # Split image into quadrants and compare brightness
        h_split = img_array.shape[0] // 2
        w_split = img_array.shape[1] // 2
        
        quadrants = [
            np.mean(hsv[0:h_split, 0:w_split, 2]),
            np.mean(hsv[0:h_split, w_split:, 2]),
            np.mean(hsv[h_split:, 0:w_split, 2]),
            np.mean(hsv[h_split:, w_split:, 2])
        ]
        
        tone_variance = np.std(quadrants)
        if tone_variance > 30:
            tone = 'notable variation'
        elif tone_variance > 15:
            tone = 'slightly uneven'
        else:
            tone = 'even'
        
        return {
            'lighting': lighting,
            'tone': tone,
            'redness': redness,
            'brightness': round(float(brightness), 2),
            'red_coverage': round(float(red_ratio) * 100, 2)
        }
    
    except Exception as e:
        print(f"Error analyzing image: {str(e)}")
        return None

@app.route('/api/analyze-skin', methods=['POST'])
def analyze_skin():
    """
    Endpoint to analyze skin image.
    Expects multipart form data with 'image' field.
    """
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    image_file = request.files['image']
    if image_file.filename == '':
        return jsonify({'error': 'No image selected'}), 400
    
    try:
        # Read image bytes
        image_bytes = image_file.read()
        
        # Analyze the image
        analysis = analyze_skin_image(image_bytes)
        
        if analysis is None:
            return jsonify({'error': 'Failed to analyze image'}), 500
        
        return jsonify({'analysis': analysis}), 200
    
    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return jsonify({'error': 'Failed to process image'}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    print("🎯 DermaSense AI Backend running on http://localhost:5000")
    print("📡 CORS enabled for cross-origin requests")
    app.run(debug=True, host='localhost', port=5000)
