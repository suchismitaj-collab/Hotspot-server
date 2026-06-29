from flask import Flask, request, jsonify
import cv2
import base64

app = Flask(__name__)


def capture_selfie_bytes():
    """Capture image from laptop webcam (index 1) - no file saved to disk"""
    cap = cv2.VideoCapture(1)
    if cap.isOpened():
        ret, frame = cap.read()
        cap.release()
        if ret:
            success, buffer = cv2.imencode('.jpg', frame)
            if success:
                return buffer.tobytes()
    return None


@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', 'Friend')
    img_bytes = capture_selfie_bytes()

    if img_bytes:
        img_base64 = base64.b64encode(img_bytes).decode('utf-8')

        return f'''
        <html>
        <body style="text-align:center; font-family:Arial; background:#222; color:white; padding:50px;">
            <h1>Hello {name}! </h1>
            <img src="data:image/jpeg;base64,{img_base64}" 
                 style="max-width:300px; border-radius:10px; margin-top:20px;">
        </body>
        </html>
        '''
    else:
        return f"<h1>Hello {name}! </h1><p>(Camera not available)</p>"


@app.route('/')
def index():
    return '''
    <h2> Hotspot Server Running!</h2>
    <p>Try: <a href="/greet?name=Suchismita">/greet?name=Suchismita</a></p>
    '''


if __name__ == '__main__':
    print(" Server started! Connect phone to hotspot and visit:")
    print("   http://192.168.137.1:5000/greet?name=YourName")
    app.run(host='0.0.0.0', port=5000, debug=True)