# Transcription Data

This directory stores the two independent IVTFF EVA transcriptions used across experiments for cross-verification:

| File | Description | Source |
| --- | --- | --- |
| `ZL3b-n.txt` | Primary transcription (Zandbergen-Landini IVTFF EVA 2.0, v3b, May 2025) | `voynich.nu/data/ZL3b-n.txt` |
| `IT2a-n.txt` | Independent Takahashi EVA transcription | `voynich.nu/data/IT2a-n.txt` |

## Known Parser Pitfalls (Read Before Writing New Scripts)
- **`<->` illustration gap markers:** Do **not** delete `<->` with an empty string `""`; replace it with a delimiter/token break so words separated by a plant stem are not fused (e.g., `daiin<->cthey` must remain two tokens, not `daiincthey`).
- **`{...}` inline comments/ligature notes:** Stripping `{...}` vs unwrapping `{}` shifts total token count slightly (`~0.3%`, e.g. `38,966` vs `38,835` tokens; `850` vs `848` `daiin`). Always state your choice in your experiment report.
- **Line & folio headers:** Respect IVTFF folio/line prefixes (`<f1r.1,@P0>`) when measuring cross-line vs intra-line statistics and when isolating Currier A/B or Hand 1–5 subsets.
