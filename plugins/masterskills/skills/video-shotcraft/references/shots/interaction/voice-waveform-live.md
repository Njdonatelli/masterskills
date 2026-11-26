---
name: voice-waveform-live
summary: A capsule drives 64 live bars from a speech-pause envelope scrolling left, shrinking to dots on pauses and collapsing into a chat bubble on send
use: Voice input or AI assistant "listening now" shots, and empty scenes needing active life for 5+ seconds
duration: 172f (~5.7s: 14f entry + 1.4s speak + 0.8s pause + 1.4s speak + 0.8s collapse + 0.7s hold)
energy: Medium (functional live pulse rather than decorative flash)
---

## Intent
Show **functional** voice activity ("the app hears you") instead of decorative bars dancing to background music.
Bars surge during speech, shrink to a dotted standby line during pauses, and scroll leftward across `6s+` without extra UI.
Unlike `gauge-readout-moves` (showing one numeric jump), this shot tracks live continuous listening with no end number.

## Core Motion
- **Deterministic seeded noise** (`mulberry32` at integer steps + `smoothstep`, zero `Math.random`) guarantees repeatable renders and continuous frames.
- History scroll: sample bar `i` at `t = f - (N-1-i)·1.6` so the rightmost bar shows "now" while history flows left.
- Bar height = speech envelope (`seg` trapezoid × syllable `0.55+0.45·noise`) × center bell `sin^0.8` × jitter (`0.35+0.65·noise`), floored at `6px` dots.
- Submit collapse: button presses `scale 1→0.82→1` (`3f`), bars `ease-in` (`12f`) to `0.06`, and mic rings pulse with speech level.
- Demo adds `92px` bold captions appearing on each syllable start before shrinking into an accent sent chat bubble.

## Parameter Table
| Parameter | Typical Value | Tuning Notes |
|------|--------|----------|
| Bar count / gap | `64` bars, `5px` gap (`1240px` pill, `~820px` wave zone) | Below `40` bars looks like a basic EQ. Past `90` blurs changes. |
| Scroll rate | `1.6` frames per sample | Lower values look erratic, while higher values lose scrolling flow. |
| Speech envelope | Trapezoid `seg` (`5f` rise, `7f` fall), speaks `15–57f`, pauses `80–124f` | Collapse pauses cleanly to dots so active speech contrasts clearly. |
| Syllable noise | `0.55 + 0.45·noiseAt(t/4.5)` | Without syllable noise, speech forms one smooth hill instead of spoken rhythm. |
| Center weight | `sin^0.8` spatial curve | Flat weights look like an audio EQ. Exponents past `1.5` isolate center bars. |
| Silence clamp | `max 6px` neutral dots vs accent speech gradient | Clamping to `0` looks disconnected, whereas `6px` dots show standby listening. |
| Submit collapse | `12f ease-in` to `0.06` + `3f` button bounce | Collapsing reads as sending data, whereas fading out looks passive. |
| Caption sync | Word enters `8f` blur-to-sharp at syllable `rise` start | Leading waveform spoils speech, while `10f+` lag feels delayed. |
| Bubble send | `22f EASE.swift` lift + `scale 0.72` + `10f` bubble/white text fade | Simply fading captions loses the "message sent" finish. |

## Known Pitfalls
- Demo tests warm light-mode UI (`"Shotcraft is listening"`). Verify parameters with real assets on first live use.
- **Sync speech envelopes to real voiceover tracks whenever audio carries speech.** Use synthetic envelopes only on music-only edits.
- For dark-mode films, switch the white capsule (`1.5px` top highlight, twin shadows) to a `1.5px` gradient-border glass pill.
- Keep the linear SVG microphone icon (replaced older emoji stubs) and swap with brand icons as needed.
- Sound: voiceover fits best. Pair the submit click with a soft pop and a short downward whoosh during bar collapse.

## Reference Code
demos/interaction/voice-waveform-live/
(VoiceWaveformLive.tsx)
Source clip: raycast-teams 19.5–26.0s
