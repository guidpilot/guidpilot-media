"""Chaîne de production des vidéos du lot 28/12/2026 → 03/01/2027 : voix (voix/2026-12-28_<clé>.mp3) → wav normalisé →
gabarit V4 → rendu HyperFrames → musique (mixer.sh) → image 0 de contrôle.
Usage : python3 build_lot_2026-12-28.py <clé> [<clé> ...]"""
import glob, importlib.util, os, pathlib, subprocess, sys
A = pathlib.Path(__file__).resolve().parent; R = A.parent
spec = importlib.util.spec_from_file_location("sp", A / "reels" / "specs_2026-12-28.py"); sp = importlib.util.module_from_spec(spec); spec.loader.exec_module(sp)
os.environ["HYPERFRAMES_BROWSER_PATH"] = glob.glob("/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell")[0]
run = lambda *a, **k: subprocess.run(a, check=True, **k)
for key in sys.argv[1:]:
    s = sp.ALL[key]; reel = key in sp.REELS
    mp3 = R / "voix" / f"2026-12-28_{key}.mp3"; wav = A / "build" / f"voix_{key}.wav"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)], capture_output=True, text=True).stdout)
    tempo = "atempo=1.06," if (reel and dur > 26) else ""
    run("ffmpeg", "-loglevel", "error", "-y", "-i", str(mp3), "-af", tempo + "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", str(wav))
    sp.v4.build(s, str(wav))
    d = A / "build" / s["slug"]; raw = A / "build" / (s["slug"] + "_raw.mp4")
    r = subprocess.run(["npx", "hyperframes", "render", "--output", str(raw)], cwd=d, capture_output=True, text=True)
    if not raw.exists(): print(r.stdout[-800:], r.stderr[-800:]); sys.exit(1)
    out = (R / "2026-12-28_au_03" / (s["slug"] + ".mp4")) if reel else (R / "tiktok" / "lot-2026-12-28" / s["file"])
    out.parent.mkdir(parents=True, exist_ok=True)
    run("bash", str(A / "musique" / "mixer.sh"), str(raw), str(wav), s["music"], str(out), stdout=subprocess.DEVNULL)
    run("ffmpeg", "-loglevel", "error", "-y", "-i", str(out), "-frames:v", "1", "-vf", "scale=270:-1", str(A / "build" / f"f0_{key}.png"))
    d2 = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout)
    print(f"FAIT {key} voix {dur:.1f}s {'(accélérée 6 %) ' if tempo else ''}→ {out.name} {d2:.1f}s {out.stat().st_size // 1024} Ko", flush=True)
