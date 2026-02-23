import os
import cv2
import mediapipe as mp
import base64
import io
import numpy as np
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from gtts import gTTS

app = FastAPI()

# AI Setup: Using MediaPipe for fast face detection
mp_face = mp.solutions.face_detection
face_detection = mp_face.FaceDetection(model_selection=0, min_detection_confidence=0.5)


@app.get("/")
async def get():
    here = os.path.dirname(__file__)
    index_path = os.path.join(here, "index.html")
    with open(index_path, "r") as f:
        return HTMLResponse(content=f.read())


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            # Decode the image sent from the browser
            if "," in data:
                encoded = data.split(",", 1)[1]
            else:
                encoded = data
            binary_data = base64.b64decode(encoded)
            nparr = np.frombuffer(binary_data, np.uint8)
            frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            # AI Analysis
            results = face_detection.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            
            message = "Path is clear."
            if results.detections:
                count = len(results.detections)
                message = f"I see {count} person in front of you."

            # Text-to-Speech Conversion
            tts = gTTS(text=message, lang='en')
            audio_fp = io.BytesIO()
            tts.write_to_fp(audio_fp)
            audio_fp.seek(0)
            audio_b64 = base64.b64encode(audio_fp.read()).decode('utf-8')

            # Send back to the user
            await websocket.send_json({"text": message, "audio": audio_b64})
    except WebSocketDisconnect:
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=port)
