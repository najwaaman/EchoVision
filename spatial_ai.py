import cv2
import requests
import edge_tts
import pygame
import os
import time
import asyncio
import threading
import base64

print("[LOG 1/4] Initializing audio engine...")
pygame.mixer.init()
ENGLISH_VOICE = "en-US-EmmaNeural"
TAMIL_VOICE = "ta-IN-PallaviNeural"

API_KEY = "AQ.Ab8RN6JDf2JkoOjFziG8rQleRPWZ0ptldptbu12Wg6RW7uoDsA"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

def generate_and_play_audio(text, voice):
    filename = "world_alert.mp3"
    async def amain():
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(filename)
    asyncio.run(amain())
    try:
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.05)
        pygame.mixer.music.unload()
        os.remove(filename)
    except Exception as e:
        pass

def speak_scene_description(english_desc, tamil_desc):
    def run_speech():
        generate_and_play_audio(english_desc, ENGLISH_VOICE)
        time.sleep(0.3)
        generate_and_play_audio(tamil_desc, TAMIL_VOICE)
    threading.Thread(target=run_speech, daemon=True).start()

print("[LOG 2/4] Connecting to webcam...")
cap = cv2.VideoCapture(0)

print("[LOG 3/4] AI Engine configured with Auto-Recovery Safeguards.")
print("👉 PRESS 'SPACEBAR' inside the camera window to manually scan!")
print("👉 Or wait 12 seconds for auto-scan.")
last_analysis_time = 0

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    current_time = time.time()
    key_pressed = cv2.waitKey(1) & 0xFF
    
    # Trigger if 12 seconds pass OR if you manually press Spacebar (code 32)
    if (current_time - last_analysis_time > 12) or (key_pressed == 32):
        last_analysis_time = current_time
        
        _, buffer = cv2.imencode('.jpg', frame)
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        
        def analyze_frame(base64_data):
            try:
                payload = {
                    "contents": [{
                        "parts": [
                            {"text": "You are a real-time guiding assistant for a visually impaired person. Describe any immediate obstacles, paths, or dangers right in front of the camera in exactly one short sentence. Provide response in two lines. Line 1: English. Line 2: Tamil translation."},
                            {"inlineData": {"mimeType": "image/jpeg", "data": base64_data}}
                        ]
                    }]
                }
                
                response = requests.post(API_URL, json=payload, headers={'Content-Type': 'application/json'})
                res_json = response.json()
                
                if "candidates" in res_json:
                    text_response = res_json["candidates"][0]["content"]["parts"][0]["text"]
                    lines = text_response.strip().split('\n')
                    if len(lines) >= 2:
                        eng_alert = lines[0].replace("Line 1:", "").strip()
                        tam_alert = lines[1].replace("Line 2:", "").strip()
                        print(f"\n[AI Speech] English: {eng_alert}")
                        print(f"[AI Speech] Tamil: {tam_alert}")
                        speak_scene_description(eng_alert, tam_alert)
                elif "error" in res_json and res_json["error"].get("code") == 429:
                    print("\n⏳ [Safeguard] Google quota full. Pausing requests for a moment to reset...")
                else:
                    print("\n[Notice] System cooling down... Waiting for next interval.")
            except Exception as e:
                print("System Handling Loop...", e)

        threading.Thread(target=analyze_frame, args=(img_base64,), daemon=True).start()

    cv2.imshow("EchoVision - Universal Vision Assistant", frame)
    if key_pressed == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()