#!/usr/bin/env python3
"""
Generate human-like neural MP3 voice clips for POT Master Studio v4 (all 233 cards).
Uses free Microsoft Edge neural voices via edge-tts (no API key required).

Works both locally on your PC AND automatically inside GitHub Actions!
    pip install edge-tts
    python generate_audio.py --unit 1          # preview Unit 1 first
    python generate_audio.py --lang both       # generate all 12 units (EN + HI)
"""
import argparse, asyncio, json, os, sys

try:
    import edge_tts
except ImportError:
    print("[!] Missing package 'edge-tts'. Run: pip install edge-tts")
    sys.exit(1)

DEFAULT_EN = "en-IN-NeerjaExpressiveNeural"
FALLBACK_EN = "en-IN-NeerjaNeural"
DEFAULT_HI = "hi-IN-SwaraNeural"
FALLBACK_HI = "hi-IN-MadhurNeural"

async def synth_one(text, voice, rate, pitch, out_path):
    tmp = out_path + ".part"
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
    await comm.save(tmp)
    os.replace(tmp, out_path)

async def resolve_voice(requested, fallback):
    try:
        voices = await edge_tts.list_voices()
        names = {v.get("ShortName") for v in voices}
        if requested in names:
            return requested
        if fallback in names:
            print(f"[i] Voice '{requested}' unavailable; falling back to '{fallback}'.")
            return fallback
    except Exception:
        pass
    return requested

async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scripts", default="narration_scripts_233.json")
    ap.add_argument("--out", default="audio")
    ap.add_argument("--lang", choices=["en", "hi", "both"], default="both")
    ap.add_argument("--unit", type=int, default=0, help="0 = all 12 units, or 1..12")
    ap.add_argument("--en-voice", default=DEFAULT_EN)
    ap.add_argument("--hi-voice", default=DEFAULT_HI)
    ap.add_argument("--rate", default="-4%", help="e.g. -8% calm, +0% normal, +10% brisk")
    ap.add_argument("--pitch", default="+0Hz", help="e.g. -2Hz warmer, +0Hz natural")
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()

    en_voice = await resolve_voice(args.en_voice, FALLBACK_EN)
    hi_voice = await resolve_voice(args.hi_voice, FALLBACK_HI)

    with open(args.scripts, "r", encoding="utf-8") as f:
        data = json.load(f)
    items = [it for it in data["items"] if args.unit == 0 or it["unit"] == args.unit]
    if not items:
        print("[!] No matching items.")
        return

    os.makedirs(args.out, exist_ok=True)
    idx_path = os.path.join(args.out, "index.json")
    clips = {}
    if os.path.exists(idx_path):
        try:
            clips = json.load(open(idx_path, "r", encoding="utf-8")).get("clips", {})
        except Exception:
            clips = {}

    langs = ["en", "hi"] if args.lang == "both" else [args.lang]
    total = len(items) * len(langs)
    done = 0
    failed = 0

    for it in items:
        cid = it["id"]
        clips.setdefault(cid, {})
        for lg in langs:
            fn = it["en_file"] if lg == "en" else it["hi_file"]
            text = it["en"] if lg == "en" else it["hi"]
            voice = en_voice if lg == "en" else hi_voice
            out_path = os.path.join(args.out, fn)
            done += 1
            if os.path.exists(out_path) and os.path.getsize(out_path) > 500 and not args.overwrite:
                clips[cid][lg] = fn
                print(f"[{done}/{total}] Skip existing: {fn}")
                continue
            ok = False
            for attempt in range(1, 4):
                try:
                    await synth_one(text, voice, args.rate, args.pitch, out_path)
                    clips[cid][lg] = fn
                    print(f"[{done}/{total}] OK: {fn} ({voice})")
                    ok = True
                    break
                except Exception as e:
                    print(f"[{done}/{total}] Retry {attempt}/3 for {fn}: {e}")
                    await asyncio.sleep(1.5 * attempt)
            if not ok:
                failed += 1
        with open(idx_path, "w", encoding="utf-8") as f:
            json.dump({"en_voice": en_voice, "hi_voice": hi_voice, "clips": clips}, f, indent=2)

    print(f"\nFinished! {total - failed}/{total} clips ready in {idx_path} (failed: {failed}).")

if __name__ == "__main__":
    asyncio.run(main())
