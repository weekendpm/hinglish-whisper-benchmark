"""
Generate TTS audio clips for Hinglish-Whisper benchmark.
Clips are synthetic (gTTS). Marked as such in ground_truth.csv.
Categories:
  01 - Pure Hindi
  02 - Pure English (Indian context)
  03 - Hinglish (code-mixed)
  04 - Indian names / places
  05 - Addresses + PIN codes
  06 - Call-center phrases (multilingual)
"""

from gtts import gTTS
import csv
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "clips")
os.makedirs(OUTPUT_DIR, exist_ok=True)

CLIPS = [
    # id, text, lang, category, tts_lang_code
    # --- Pure Hindi ---
    ("01_hindi_01", "मेरा नाम राहुल है और मैं मुंबई में रहता हूँ।", "hi", "pure_hindi", "hi"),
    ("01_hindi_02", "आपका ऑर्डर कल तक डिलीवर हो जाएगा।", "hi", "pure_hindi", "hi"),
    ("01_hindi_03", "कृपया अपना पासवर्ड दोबारा दर्ज करें।", "hi", "pure_hindi", "hi"),

    # --- Pure English (Indian context) ---
    ("02_english_01", "My account number is 9876543210 and I need to reset my UPI PIN.", "en", "pure_english_indian", "en-in"),
    ("02_english_02", "Please check the EMI status for my loan taken from HDFC Bank.", "en", "pure_english_indian", "en-in"),
    ("02_english_03", "The delivery will reach Koramangala by Tuesday evening.", "en", "pure_english_indian", "en-in"),

    # --- Hinglish code-mixed ---
    ("03_hinglish_01", "Mera order abhi tak deliver nahi hua, please check karo.", "hi", "hinglish", "hi"),
    ("03_hinglish_02", "Aaj meeting 3 baje hai, uske baad hum lunch pe chalenge.", "hi", "hinglish", "hi"),
    ("03_hinglish_03", "Yeh app bahut slow hai, loading time kam karo please.", "hi", "hinglish", "hi"),
    ("03_hinglish_04", "Maine already payment kar diya hai, refund kab milega?", "hi", "hinglish", "hi"),
    ("03_hinglish_05", "Support team se baat karni hai, hold pe mat rakho.", "hi", "hinglish", "hi"),

    # --- Indian names and places ---
    ("04_names_01", "Priya Krishnamurthy se baat karni hai accounts department mein.", "hi", "indian_names", "hi"),
    ("04_names_02", "Venkatesh Subramaniam ka order Thiruvananthapuram branch pe hai.", "hi", "indian_names", "hi"),
    ("04_names_03", "Please connect me to Abhijit Bhattacharya from the Kolkata office.", "en", "indian_names", "en-in"),

    # --- Addresses and PIN codes ---
    ("05_address_01", "Mera address hai 42 Linking Road, Bandra West, Mumbai 400050.", "hi", "address_pin", "hi"),
    ("05_address_02", "Please deliver to flat number 7B, Indiranagar, Bengaluru, PIN 560038.", "en", "address_pin", "en-in"),
    ("05_address_03", "Gurgaon sector 29, Haryana, pin code 122001 pe bhej do.", "hi", "address_pin", "hi"),

    # --- Call-center multilingual phrases ---
    ("06_callcenter_01", "Aapka complaint number hai CR-4421, hum 48 ghante mein resolve karenge.", "hi", "callcenter", "hi"),
    ("06_callcenter_02", "Your ticket ID is TKT dash 9 9 8 7, escalation team will call back.", "en", "callcenter", "en-in"),
    ("06_callcenter_03", "Main aapki problem samajh gaya, ek minute hold karein please.", "hi", "callcenter", "hi"),
]

def generate():
    rows = [["clip_id", "text", "language", "category", "source", "filepath"]]

    for clip_id, text, lang, category, tts_code in CLIPS:
        fname = f"{clip_id}.mp3"
        fpath = os.path.join(OUTPUT_DIR, fname)
        rel_path = f"clips/{fname}"

        print(f"Generating {clip_id} ...")
        tts = gTTS(text=text, lang=tts_code, slow=False)
        tts.save(fpath)

        rows.append([clip_id, text, lang, category, "gtts_synthetic", rel_path])

    csv_path = os.path.join(os.path.dirname(__file__), "..", "ground_truth.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print(f"\nDone. {len(CLIPS)} clips. ground_truth.csv written.")

if __name__ == "__main__":
    generate()
