"""
Ses kaydindan kelime-seviyesi zaman damgasi cikarir (beat-senkron icin).
Cikti: Remotion @remotion/captions uyumlu JSON + sahne beat ozeti.

Kullanim:
  python transcribe.py <audio.wav> <out.json> [model]
  model: tiny|base|small|medium  (varsayilan base)

SCRIPT_INGEST bu ciktiyi kullanir: parantezli yonergedeki cue kelimesini
words[] icinde arar, o kelimenin startMs'ini animasyon beat'i yapar.
"""
import sys, json
from faster_whisper import WhisperModel

def main():
    audio = sys.argv[1]
    out = sys.argv[2]
    model_name = sys.argv[3] if len(sys.argv) > 3 else "base"

    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, info = model.transcribe(audio, word_timestamps=True)

    captions = []   # Remotion Caption[]
    words_flat = []
    for seg in segments:
        if not seg.words:
            continue
        for w in seg.words:
            start_ms = round(w.start * 1000)
            end_ms = round(w.end * 1000)
            captions.append({
                "text": w.word,
                "startMs": start_ms,
                "endMs": end_ms,
                "timestampMs": round((start_ms + end_ms) / 2),
                "confidence": round(w.probability, 3),
            })
            words_flat.append((w.word.strip().lower(), start_ms))

    result = {
        "language": info.language,
        "durationMs": round(info.duration * 1000),
        "wordCount": len(captions),
        "captions": captions,
    }
    with open(out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"lang={info.language} dur={info.duration:.1f}s words={len(captions)}")
    print("--- ilk 40 kelime (beat cue eslemesi icin) ---")
    for word, ms in words_flat[:40]:
        print(f"{ms:>6}ms  {word}")

if __name__ == "__main__":
    main()
