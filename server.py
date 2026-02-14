from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sounddevice as sd
import numpy as np
import cv2
from ultralytics import YOLO
import time

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

roads = ["Road A", "Road B", "Road C", "Road D"]
current_green = "Road A"

audio_duration = 5
sample_rate = 44100
AUDIO_THRESHOLD = 50


# ---------------- AUDIO SIREN ----------------
def detect_siren():
    audio = sd.rec(
        int(audio_duration * sample_rate),
        samplerate=sample_rate,
        channels=1
    )
    sd.wait()
    audio = audio.flatten()

    fft = np.fft.fft(audio)
    freqs = np.fft.fftfreq(len(fft), 1/sample_rate)
    mag = np.abs(fft)

    positive_freqs = freqs[:len(freqs)//2]
    positive_mag = mag[:len(mag)//2]

    siren_band = (positive_freqs > 700) & (positive_freqs < 1600)
    band_energy = np.mean(positive_mag[siren_band])

    return band_energy > AUDIO_THRESHOLD


# ---------------- CAMERA YOLO ----------------
def detect_vehicle_visual():

    model = YOLO("yolov8n.pt")
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return False

    detected = False
    frames = 0

    while frames < 30:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)

        for result in results:
            for box in result.boxes:
                label = model.names[int(box.cls)]
                conf = float(box.conf[0])

                if label in ["car", "truck", "bus"] and conf > 0.5:
                    detected = True

        frames += 1

    cap.release()
    return detected


# ---------------- API ----------------
@app.get("/")
def home():
    return {"message": "AI Traffic Server Running"}


@app.get("/detect-emergency")
def detect():

    audio_emergency = detect_siren()
    visual_vehicle = detect_vehicle_visual()

    if audio_emergency or visual_vehicle:
        return {
            "emergency": True,
            "green_signal": "Road A",
            "message": "Emergency vehicle detected"
        }

    return {
        "emergency": False,
        "green_signal": current_green,
        "message": "Normal traffic"
    }
