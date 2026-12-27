---
name: audio-cleanup-loudness
description: Clean phone-recorded voiceover and mix it with music at a measured loudness (−14 LUFS) with safe true peak, in the right processing order. Use when cleaning voiceover or mixing music for a reel, podcast, or video.
category: audio
---

# Audio Cleanup & Loudness

An original library skill. Most reel-audio problems are order, not microphone: amplifying before cleaning amplifies the noise with the voice.

## 1. Processing order

1) Trim silence and excess breaths. 2) High-pass around 80 Hz for room rumble. 3) Light noise reduction (overdoing it sounds metallic). 4) EQ: cut mud 200–400 Hz if needed, gentle presence lift 3–5 kHz. 5) Gentle compression to even out sentences. 6) Peak limiting last. Do not reverse the order.

## 2. Mixing with music

Voice is the hero: duck music under speech so words need no effort, raise it in gaps and the ending. Test on a small phone speaker — clear there means clear almost anywhere. Synthesized/substitute music is disclosed as such, and any track's rights are checked before publishing.

## 3. Measured loudness

Target a master around −14 LUFS integrated and true peak ≤ −1.5 dBTP for common platforms, measured with a real loudness meter, not peak meters alone. Too quiet reads weak next to other videos; over-compressed reads fatiguing. Report measured values at delivery.

## 4. Final listen

Hear start and end in full: abrupt cut? clipped word? music swamping the first sentence? Confirm the exported file actually has an audio track and cuts land on the beat if the edit is musical.

## Honest limits

Cleanup cannot turn a distant, noisy recording into studio voice; the real fix is re-recording closer in a quieter room. Platform targets change — verify current ones.

---

*Original skill from [Maharat Library](https://github.com/maharat-library/maharat-library) — bilingual Arabic/English creative skills for AI agents. MIT licensed.*
