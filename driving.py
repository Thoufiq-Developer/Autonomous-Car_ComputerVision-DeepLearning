import eventlet
import socketio
import numpy as np
from flask import Flask
from tensorflow.keras.models import load_model
from tensorflow.keras.losses import MeanSquaredError
import base64
from io import BytesIO
from PIL import Image
import cv2

sio = socketio.Server()
app = Flask(__name__)
speed_limit = 10

def preprocessing(img):
    img = img[60:135, :, :]
    img = cv2.cvtColor(img, cv2.COLOR_RGB2YUV)
    img = cv2.GaussianBlur(img, (3, 3), 0)
    img = cv2.resize(img, (200, 66))
    img = img / 255.0
    return img

@sio.on('connect')
def connect(sid, environ):
    print("Simulator connected:", sid)
    send_control(0, 0)

def send_control(steering_angle, throttle):
    sio.emit('steer', data={
        'steering_angle': str(steering_angle),
        'throttle': str(throttle)
    })

@sio.on('telemetry')
def telemetry(sid, data):
    if data is None:
        return
    speed = float(data["speed"])
    image = Image.open(BytesIO(base64.b64decode(data["image"])))
    image = np.asarray(image)
    image = preprocessing(image)
    image = np.expand_dims(image, axis=0)
    steering_angle = float(model.predict(image, verbose=0))
    throttle = 1.0 - speed / speed_limit
    print(f"Steering: {steering_angle:.4f}, Throttle: {throttle:.4f}, Speed: {speed:.2f}")
    send_control(steering_angle, throttle)

if __name__ == "__main__":
    model = load_model("model/NeuroCar.h5",compile=False)
    model.compile(optimizer="adam", loss=MeanSquaredError(), metrics=["mse"])

    app = socketio.Middleware(sio, app)
    eventlet.wsgi.server(eventlet.listen(("", 4567)), app)
