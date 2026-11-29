"""Transkripsi audio + timestamp via Gemini (untuk QA voice-over)."""
import base64, json, sys, urllib.request, urllib.error
wav, model = sys.argv[1], sys.argv[2]
b64 = base64.b64encode(open(wav, 'rb').read()).decode()
prompt = "Transcribe this audio exactly as spoken, word by word, in whatever language it is (Indonesian or English). Output only the transcript."
body = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mpeg", "data": b64}}, {"text": prompt}]}], "generationConfig": {"thinkingConfig": {"thinkingLevel": "low"}}}
url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
import time
for attempt in range(6):
    try:
        d = json.load(urllib.request.urlopen(req, timeout=240)); break
    except urllib.error.HTTPError as e:
        if e.code in (429, 503) and attempt < 5: time.sleep(30); continue
        print("HTTP", e.code, e.read().decode()[:200]); raise SystemExit(1)
print(d["candidates"][0]["content"]["parts"][0]["text"])
