from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# Your Colab AI endpoint (we'll set this in Step 3)
COLAB_AI_URL = "https://YOUR_NGROK_URL/process"

@app.route('/whatsapp', methods=['POST'])
def whatsapp():
    # Twilio sends: From, MediaUrl0 (if voice note), Body (if text)
    from_number = request.values.get('From')
    media_url = request.values.get('MediaUrl0')  # Voice note URL
    body = request.values.get('Body', '')
    
    if media_url:
        # Forward voice note to your AI
        ai_response = requests.post(COLAB_AI_URL, json={
            "audio_url": media_url,
            "phone": from_number,
            "platform": "whatsapp"
        })
        advice = ai_response.json().get("advice", "Asante kwa subira.")
        
        # Reply with text (Twilio WhatsApp doesn't support voice replies yet)
        return f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Message>{advice}</Message>
        </Response>"""
    
    else:
        # First message: instructions
        return """<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Message>Karibu Siri ya Wakulima! 🌾\n\nBonyeza ikoni ya mikrofoni na usisite kuelezea tatizo lako la shamba.\n\nWelcome! Press the mic icon and describe your farm problem.</Message>
        </Response>"""

@app.route('/')
def home():
    return "Global AI Co-Pilot - OK"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))