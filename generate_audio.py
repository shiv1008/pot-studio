#!/usr/bin/env python3
"""
POT Master Studio v5 — 5x Faster Parallel Multi-Accent Neural MP3 Generator
Uses free Microsoft Edge Neural / Multilingual Neural voices via edge-tts (no API key).
Generates human-like, non-robotic studio MP3 clips for all 14 CITS/NIMI POT units (276 cards).
"""
import argparse, asyncio, json, os, sys, time

try:
    import edge_tts
except ImportError:
    print("[!] Missing package 'edge-tts'. Run: pip install --upgrade edge-tts")
    sys.exit(1)

ACCENT_CATALOG = {
    "en-IN": {"label": "Indian English (Default)", "lang": "en", "voice": "en-IN-NeerjaExpressiveNeural", "fallback": "en-IN-NeerjaNeural"},
    "hi-IN": {"label": "Indian Hindi (Swara)",     "lang": "hi", "voice": "hi-IN-SwaraNeural",            "fallback": "hi-IN-MadhurNeural"},
    "en-GB": {"label": "British English",          "lang": "en", "voice": "en-GB-SoniaNeural",            "fallback": "en-GB-RyanNeural"},
    "en-US": {"label": "American English",         "lang": "en", "voice": "en-US-AriaNeural",             "fallback": "en-US-JennyNeural"},
    "en-AU": {"label": "Australian English",       "lang": "en", "voice": "en-AU-NatashaNeural",          "fallback": "en-AU-WilliamNeural"},
    "en-IE": {"label": "Irish English",            "lang": "en", "voice": "en-IE-EmilyNeural",            "fallback": "en-IE-ConnorNeural"},
    "en-SC": {"label": "Scottish / Celtic UK",     "lang": "en", "voice": "en-GB-RyanNeural",             "fallback": "en-IE-ConnorNeural"},
    "en-NG": {"label": "Nigerian English",         "lang": "en", "voice": "en-NG-EzinneNeural",           "fallback": "en-NG-AbeoNeural"},
    "ja-JP": {"label": "Japanese Accent (EN)",     "lang": "en", "voice": "ja-JP-NanamiNeural",           "fallback": "ja-JP-KeitaNeural"},
    "ru-RU": {"label": "Russian Accent (EN)",      "lang": "en", "voice": "ru-RU-SvetlanaNeural",         "fallback": "ru-RU-DmitryNeural"},
    "it-IT": {"label": "Italian Accent (EN)",      "lang": "en", "voice": "it-IT-GiuseppeMultilingualNeural", "fallback": "it-IT-ElsaNeural"},
    "ko-KR": {"label": "Korean Accent (EN)",       "lang": "en", "voice": "ko-KR-HyunsuMultilingualNeural",   "fallback": "ko-KR-SunHiNeural"},
    "fr-FR": {"label": "French Accent (EN)",       "lang": "en", "voice": "fr-FR-VivienneMultilingualNeural", "fallback": "fr-FR-DeniseNeural"},
    "de-DE": {"label": "German Accent (EN)",       "lang": "en", "voice": "de-DE-SeraphinaMultilingualNeural","fallback": "de-DE-KatjaNeural"},
    "es-ES": {"label": "Spanish Accent (EN)",      "lang": "en", "voice": "es-ES-ElviraNeural",           "fallback": "es-ES-AlvaroNeural"},
}

async def resolve_voice(requested, fallback):
    try:
        voices = await edge_tts.list_voices()
        names = {v.get("ShortName") for v in voices}
        if requested in names: return requested
        if fallback in names:
            print(f"[i] Voice '{requested}' unavailable; falling back to '{fallback}'.")
            return fallback
    except Exception as e:
        print(f"[i] Could not fetch live voice list ({e}); using '{requested}'.")
    return requested

async def synth_clip(sem, text, voice, rate, pitch, out_path, overwrite):
    if not overwrite and os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return "skipped"
    async with sem:
        for attempt in range(1, 5):
            tmp = out_path + ".part"
            try:
                comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
                await comm.save(tmp)
                if os.path.exists(tmp) and os.path.getsize(tmp) > 500:
                    os.replace(tmp, out_path)
                    return "ok"
            except Exception as e:
                if os.path.exists(tmp):
                    try: os.remove(tmp)
                    except OSError: pass
                await asyncio.sleep(1.5 * attempt)
        return "failed"

async def run_pack(accent_code, items, out_root, rate, pitch, concurrency, overwrite, custom_voice=None):
    meta = ACCENT_CATALOG[accent_code]
    voice = await resolve_voice(custom_voice or meta["voice"], meta["fallback"])
    text_key = meta["lang"]
    pack_dir = os.path.join(out_root, accent_code)
    os.makedirs(pack_dir, exist_ok=True)
    print(f"\n=== Generating [{accent_code}] {meta['label']} using {voice} ({len(items)} clips, concurrency={concurrency}) ===")
    sem = asyncio.Semaphore(max(1, min(concurrency, 8)))
    t0 = time.time()
    tasks = [(it["id"], f"{it['id']}.mp3", synth_clip(sem, it[text_key], voice, rate, pitch, os.path.join(pack_dir, f"{it['id']}.mp3"), overwrite)) for it in items]
    results = await asyncio.gather(*(t[2] for t in tasks))
    ok = skip = fail = 0
    clips_map = {}
    for (cid, fname, _), res in zip(tasks, results):
        if res == "ok": ok += 1; clips_map[cid] = f"audio/v5/{accent_code}/{fname}"
        elif res == "skipped": skip += 1; clips_map[cid] = f"audio/v5/{accent_code}/{fname}"
        else: fail += 1
    print(f"[+] Pack {accent_code} done in {time.time()-t0:.1f}s — created: {ok}, skipped: {skip}, failed: {fail}")
    return accent_code, {"label": meta["label"], "lang": text_key, "voice": voice, "clips": clips_map}

async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scripts", default="narration_scripts_v5.json")
    ap.add_argument("--out", default="audio/v5")
    ap.add_argument("--accent", default="both_default")
    ap.add_argument("--unit", type=int, default=0)
    ap.add_argument("--voice", default="")
    ap.add_argument("--rate", default="-4%")
    ap.add_argument("--pitch", default="+0Hz")
    ap.add_argument("--concurrency", type=int, default=5)
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()
    with open(args.scripts, "r", encoding="utf-8") as f: data = json.load(f)
    items = [it for it in data["items"] if args.unit == 0 or it["unit"] == args.unit]
    if not items: print(f"[!] No items found for unit={args.unit}"); sys.exit(1)
    os.makedirs(args.out, exist_ok=True)
    idx_path = os.path.join(args.out, "index.json")
    manifest = {"version": "5.0", "accents": {}}
    if os.path.exists(idx_path):
        try:
            old = json.load(open(idx_path, encoding="utf-8"))
            if isinstance(old, dict) and isinstance(old.get("accents"), dict): manifest = old
        except Exception: pass
    targets = ["en-IN", "hi-IN"] if args.accent == "both_default" else [args.accent]
    for code in targets:
        if code not in ACCENT_CATALOG: print(f"[!] Unknown accent '{code}'"); sys.exit(1)
        ac, info = await run_pack(code, items, args.out, args.rate, args.pitch, args.concurrency, args.overwrite, args.voice or None)
        merged = dict(manifest["accents"].get(ac, {}).get("clips", {}))
        merged.update(info["clips"])
        manifest["accents"][ac] = {"label": info["label"], "lang": info["lang"], "voice": info["voice"], "clips": merged}
    with open(idx_path, "w", encoding="utf-8") as f: json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"\n[OK] Updated manifest: {idx_path} (Accents: {list(manifest['accents'].keys())})")

if __name__ == "__main__":
    asyncio.run(main())
