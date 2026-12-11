# ✊✋✌️ Gesture Rock-Paper-Scissors

Play Rock-Paper-Scissors against the computer using only your hand and a webcam. No keyboard, no mouse, just show your gesture and the game does the rest.



## How it works

1. The webcam captures live video, one frame at a time.
2. [MediaPipe](https://ai.google.dev/edge/mediapipe) finds your hand and marks 21 landmark points on it.
3. The program compares each fingertip with its middle knuckle to see which fingers are up:
    - No fingers up → **Rock**
    - All four fingers up → **Paper**
    - Index and middle up, ring and pinky down → **Scissors**
4. A **debounce** check waits until you hold the gesture steady for about half a second, so one throw counts once, not once per frame.
5. The computer picks a random move, the winner is decided, and the result and score are drawn on the video.

## Features

- Real-time hand detection and gesture recognition
- Debounce logic with a progress bar, so accidental flickers don't count
- Cooldown after each round, so holding one gesture doesn't replay the round
- Live scoreboard: wins, losses and draws
- Game logic kept separate from the camera code, so it can be tested on its own

## What it teaches

| Concept | Where it shows up |
|---|---|
| Variables and data (dictionaries, lists) | `BEATS` table, `scores` |
| Decisions (if / else) | `classify()`, `decide_winner()` |
| Loops | The main video loop |
| Functions | `fingers_up()`, `classify()`, `play_round()`, `draw_text()` |
| Camera frames and video | `cv2.VideoCapture`, `frame` |
| Hand detection | MediaPipe Hands |
| Gesture recognition and debounce | `HOLD_FRAMES`, `candidate`, `count` |
| Showing results on screen | `cv2.putText`, `cv2.rectangle` |

## Requirements

- Python 3.10 to 3.12
- A webcam
- Windows, macOS or Linux



Hold your hand **upright**, palm facing the camera, about an arm's length away, with good light on it.

| Key | Action |
|---|---|
| `R` | Reset the score |
| `Q` | Quit |

To test the game rules without a camera:

```bash
python gameLogic.py
```
