"""Satu permintaan Gemini TTS untuk seluruh naskah → full.wav (24 kHz mono). Retry saat 429."""
import base64, json, sys, time, urllib.request, urllib.error, wave

OUT, VOICE = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "Puck")
MODEL = "gemini-3.8-flash-tts"
LINES = [
    "Nyatat duit di Notes HP...",
    "tapi selalu berhenti di hari ketiga?",
    "Masalahnya bukan kamu malas,",
    "tapi nggak ada sinyal aman-nya.",
    "Di Meowney Planner, tinggal catat.",
    "Status tiap kategori langsung kelihatan.",
    "Kucingnya ikut cemas kalau kamu kebablasan.",
    "Template Google Sheets, cuma tiga puluh sembilan ribu.",
    "Ambil di link bio, ya!",
]
text = ("Say in a relaxed, warm, upbeat casual Indonesian narrator tone, "
        "with a short pause between each line:\n\n" + "\n\n".join(LINES))
body = {"contents": [{"parts": [{"text": text}]}],
        "generationConfig": {"responseModalities": ["AUDIO"],
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
for attempt in range(6):
    try:
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as r:
            d = json.load(r)
        break
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:300]
        print(f"HTTP {e.code}: {msg}", flush=True)
        if e.code != 429 or attempt == 5:
            raise SystemExit(1)
        time.sleep(35)
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
with wave.open(OUT, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
print("ok", len(pcm) / 48000, "detik")
