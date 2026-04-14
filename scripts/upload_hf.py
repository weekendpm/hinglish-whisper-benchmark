"""Upload hinglish-whisper-benchmark dataset to HuggingFace."""

import os
from huggingface_hub import HfApi, create_repo

TOKEN = os.environ["HF_TOKEN"]
REPO_ID = "Primepluto/hinglish-whisper-benchmark"
BASE = os.path.join(os.path.dirname(__file__), "..")

api = HfApi(token=TOKEN)

# Create dataset repo
create_repo(REPO_ID, repo_type="dataset", token=TOKEN, exist_ok=True)
print(f"Repo ready: {REPO_ID}")

# Upload clips
clips_dir = os.path.join(BASE, "clips")
for fname in sorted(os.listdir(clips_dir)):
    if fname.endswith(".mp3"):
        fpath = os.path.join(clips_dir, fname)
        api.upload_file(
            path_or_fileobj=fpath,
            path_in_repo=f"clips/{fname}",
            repo_id=REPO_ID,
            repo_type="dataset",
            token=TOKEN,
        )
        print(f"  uploaded clips/{fname}")

# Upload CSVs
for fname in ["ground_truth.csv"]:
    api.upload_file(
        path_or_fileobj=os.path.join(BASE, fname),
        path_in_repo=fname,
        repo_id=REPO_ID,
        repo_type="dataset",
        token=TOKEN,
    )
    print(f"  uploaded {fname}")

api.upload_file(
    path_or_fileobj=os.path.join(BASE, "results", "whisper_results.csv"),
    path_in_repo="results/whisper_results.csv",
    repo_id=REPO_ID,
    repo_type="dataset",
    token=TOKEN,
)
print("  uploaded results/whisper_results.csv")

print(f"\nDataset live: https://huggingface.co/datasets/{REPO_ID}")
