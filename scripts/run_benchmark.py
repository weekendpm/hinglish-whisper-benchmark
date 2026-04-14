"""
Benchmark OpenAI whisper-1 API on Hinglish/Indian audio clips.
Outputs results/whisper_results.csv with transcription + WER per clip.
"""

import csv
import os
import time
from openai import OpenAI
from jiwer import wer

GROUND_TRUTH_CSV = os.path.join(os.path.dirname(__file__), "..", "ground_truth.csv")
CLIPS_DIR = os.path.join(os.path.dirname(__file__), "..", "clips")
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


def normalize(text: str) -> str:
    return text.strip().lower()


def load_ground_truth():
    with open(GROUND_TRUTH_CSV, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def transcribe(fpath: str, lang: str) -> str:
    with open(fpath, "rb") as f:
        response = client.audio.transcriptions.create(
            model="whisper-1",
            file=f,
            language=lang,
        )
    return response.text.strip()


def main():
    rows = load_ground_truth()
    results = []

    print("Model: whisper-1 (OpenAI API)\n")
    for row in rows:
        clip_id = row["clip_id"]
        ref = row["text"]
        category = row["category"]
        lang = row["language"]
        fpath = os.path.join(CLIPS_DIR, f"{clip_id}.mp3")

        if not os.path.exists(fpath):
            print(f"  SKIP {clip_id} — file missing")
            continue

        print(f"  {clip_id} ...", end=" ", flush=True)
        t0 = time.time()
        hyp = transcribe(fpath, lang)
        elapsed = round(time.time() - t0, 2)

        error_rate = round(wer(normalize(ref), normalize(hyp)), 4)
        print(f"WER={error_rate:.2%}  ({elapsed}s)")
        print(f"    REF: {ref}")
        print(f"    HYP: {hyp}\n")

        results.append({
            "clip_id": clip_id,
            "category": category,
            "language": lang,
            "model": "whisper-1",
            "reference": ref,
            "hypothesis": hyp,
            "wer": error_rate,
            "inference_sec": elapsed,
        })

    out_path = os.path.join(RESULTS_DIR, "whisper_results.csv")
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved → {out_path}")
    _summary(results)


def _summary(results):
    from collections import defaultdict
    print("\n=== AVG WER by category ===")
    buckets = defaultdict(list)
    for r in results:
        buckets[r["category"]].append(r["wer"])
    print(f"{'Category':<30} {'Avg WER':>8}  N")
    print("-" * 44)
    for cat, wers in sorted(buckets.items()):
        print(f"{cat:<30} {sum(wers)/len(wers):>8.2%}  {len(wers)}")


if __name__ == "__main__":
    main()
