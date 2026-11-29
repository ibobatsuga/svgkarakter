"""Contoh suara Gemini TTS untuk dibandingkan (satu kalimat yang sama, beberapa voice)."""
import base64, json, subprocess, sys, time, urllib.request, urllib.error, wave
OUT = sys.argv[1]
VOICES = sys.argv[2].split(",")
MODEL = "gemini-3.8-flash-tts"
TEXT = ("Say in a relaxed, warm, upbeat casual Indonesian narrator tone:\n\n"
        "Nyatat duit di Notes HP... tapi selalu berhenti di hari ketiga? "
        "Di Meowney Planner, tinggal catat. Ambil di link bio, ya!")
url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
for v in VOICES:
    body = {"contents": [{"parts": [{"text": TEXT}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}}}}
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(req, timeout=180)); break
        except urllib.error.HTTPError as e:
            print(v, "HTTP", e.code, flush=True)
            if e.code not in (429, 500, 503) or attempt == 5: raise SystemExit(1)
            time.sleep(35)
    pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    raw = f"{OUT}/{v}.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    # buang hening/batuk di awal-akhir, normalisasi, simpan mp3 kecil untuk didengar
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                    "silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.1,areverse,"
                    "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-b:a", "128k", f"{OUT}/contoh-suara-{v}.mp3"], check=True)
    print(v, "ok", round(len(pcm) / 48000, 1), "s", flush=True)
    time.sleep(8)
