"""Potong VO per baris, hitung time-warp animasi ↔ suara, rakit vo.wav (loudness -14 LUFS)."""
import json, subprocess, sys
T, OUT = sys.argv[1], sys.argv[2]
# (sumber, mulai, selesai) per baris — suara Fenrir; baris 1 dibuat ulang (pelafalan "Notes HP")
CLIPS = [("l1_fenrir.wav", 7.369, 9.488), ("full_fenrir.wav", 9.752, 11.644), ("full_fenrir.wav", 12.397, 14.155),
         ("full_fenrir.wav", 14.585, 16.290), ("full_fenrir.wav", 17.185, 18.932), ("full_fenrir.wav", 19.519, 21.675),
         ("full_fenrir.wav", 22.411, 24.473), ("full_fenrir.wav", 25.289, 27.695), ("full_fenrir.wav", 28.123, 29.137)]
ANIM = [0.4, 2.5, 4.6, 6.6, 8.9, 11.0, 13.0, 15.9, 18.1]   # kapan baris tampil di animasi (LINES[i].a)
ANIM_END, GAP, PAD_A, PAD_B = 21.0, 0.25, 0.03, 0.06

durs = [(b + PAD_B) - (a - PAD_A) for _, a, b in CLIPS]
R = [0.45]
for i in range(1, len(CLIPS)):
    R.append(max(R[-1] + durs[i - 1] + GAP, R[-1] + (ANIM[i] - ANIM[i - 1])))
real_end = max(R[-1] + (ANIM_END - ANIM[-1]), R[-1] + durs[-1] + 1.6)
warp = [[0, 0]] + [[r, a] for r, a in zip(R, ANIM)] + [[real_end, ANIM_END]]
json.dump({"anchors": warp, "duration": real_end}, open(f"{OUT}/warp.json", "w"), indent=1)

inputs, filt = [], []
for i, ((src, a, b), r) in enumerate(zip(CLIPS, R)):
    inputs += ["-ss", f"{a - PAD_A:.3f}", "-to", f"{b + PAD_B:.3f}", "-i", f"{T}/{src}"]
    d = durs[i]
    filt.append(f"[{i}:a]afade=t=in:d=0.012,afade=t=out:st={d - 0.03:.3f}:d=0.03,adelay={int(r * 1000)}:all=1[a{i}]")
mix = "".join(f"[a{i}]" for i in range(len(CLIPS)))
filt.append(f"{mix}amix=inputs={len(CLIPS)}:normalize=0,apad,atrim=0:{real_end:.3f},"
            "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,"
            "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[out]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]",
                "-ac", "2", f"{OUT}/vo.wav"], check=True)
for i, (r, d, a) in enumerate(zip(R, durs, ANIM), 1):
    print(f"baris {i}: suara {r:5.2f}–{r + d:5.2f}s (anim {a:4.1f}s, durasi {d:.2f}s)")
print(f"durasi video baru: {real_end:.2f}s")
