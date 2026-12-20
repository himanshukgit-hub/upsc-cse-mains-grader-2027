# `GEM-HI-01` — UPSC CSE Mains Grader (Hindi Medium) Roadmap

- **Status:** `Planned` *(Scheduled immediately after `GEM-EN-01` passes blind calibration)*
- **Topology:** Topology A (Unified Core Mains Gem — GS I–IV + Essay, mirrors `GEM-EN-01`)
- **Target Platforms:** Gemini Gem → ChatGPT Custom GPT → Claude Project

## How `GEM-HI-01` Will Be Built
Rather than crudely machine-translating English files, `GEM-HI-01` will mirror the validated 10-file KB + `< 7,500`-char prompt architecture with native Hindi adaptation:
1. **Native Hindi System Prompt (`PROMPT.md`):** Written in clear, formal Hindi administrative style (`< 7,500` chars).
2. **Devanagari Handwriting OCR Guardrails (`Slot 05`):** Handles *matra*/conjunct-consonant ambiguity safely with `[अस्पष्ट / illegible]` flags instead of hallucinating Hindi terms.
3. **Authentic UPSC Hindi Terminology (`Slots 01–04, 09–10`):** Uses official UPSC Hindi Commission terms (e.g., *संवैधानिक नैतिकता, सहकारी संघवाद, समालोचनात्मक परीक्षण, औचित्य लेखापरीक्षा, सत्यनिष्ठा, अंतरात्मा का संकट*) rather than literal English calques.
4. **Hindi-Medium Contrast Anchors (`Slots 06–08`):** Curated Low / Average / Topper Hindi-medium answer extracts across GS I–IV and Nibandh (Essay) + a dedicated Hindi Golden Test Set.
