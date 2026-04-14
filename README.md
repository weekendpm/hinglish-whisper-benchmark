# Hinglish Whisper Benchmark

A structured evaluation dataset for testing Whisper on Indian-context audio:
code-mixed Hinglish, pure Hindi, Indian English, proper nouns, addresses, and call-center phrases.

## Dataset

| Category | Clips | Description |
|---|---|---|
| `pure_hindi` | 3 | Standard Hindi sentences |
| `pure_english_indian` | 3 | English with Indian vocabulary (UPI, EMI, HDFC) |
| `hinglish` | 5 | Romanized code-mixed Hindi-English |
| `indian_names` | 3 | Indian proper nouns (names, cities) |
| `address_pin` | 3 | Addresses with Indian PIN codes |
| `callcenter` | 3 | Call-center phrases, mixed language |

**Total: 20 clips**

## Files

- `clips/` — MP3 audio files (gTTS synthetic, clearly labeled)
- `ground_truth.csv` — reference transcriptions + metadata
- `results/whisper_results.csv` — whisper-1 API output + WER per clip

## Key Findings (whisper-1, April 2025)

| Category | Avg WER |
|---|---|
| Pure English (Indian vocab) | 4% |
| Pure Hindi | 16% |
| Addresses + PINs | 37% |
| Indian names | 66% |
| Call-center (mixed) | 68% |
| Hinglish (romanized) | 100% |

Full analysis: [openai/whisper GitHub Discussion](#)

## Methodology

- Audio generated via gTTS (synthetic — not human recordings)
- Language parameter set explicitly (`hi` / `en`)
- WER computed with `jiwer`, string-level, script-sensitive
- Model: `whisper-1` via OpenAI API

## Limitations

- Synthetic audio is cleaner than real speech — real Hinglish would stress the model more
- Small sample size (20 clips) — directional, not statistically significant
- gTTS Hinglish is phonetically Hindi-dominant; real code-mixed speakers vary

## Contributing

Real human Hinglish recordings welcome — especially:
- WhatsApp voice note style (noisy, casual)
- Call-center agent phrases
- Indian names and address dictation

## Author

[@weekendpm](https://github.com/weekendpm)
