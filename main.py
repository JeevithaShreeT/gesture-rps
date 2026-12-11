import os
os.environ["GLOG_minloglevel"] = "2"

import time
import cv2
import mediapipe as mp

from gameLogic import play_round, new_scores

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

FINGER_TIPS = [8, 12, 16, 20]
FINGER_KNUCKLES = [6, 10, 14, 18]
VALID_MOVES = ("Rock", "Paper", "Scissors")

HOLD_FRAMES = 15        # frames a gesture must be held to lock in
RESULT_SECONDS = 2.5    # how long the result stays on screen

GREEN = (0, 255, 0)
RED = (0, 0, 255)
YELLOW = (0, 255, 255)
WHITE = (255, 255, 255)
RESULT_COLORS = {"You win": GREEN, "Computer wins": RED, "Draw": YELLOW}


def fingers_up(hand):
    up = []
    for tip, knuckle in zip(FINGER_TIPS, FINGER_KNUCKLES):
        up.append(hand.landmark[tip].y < hand.landmark[knuckle].y)
    return up


def classify(up):
    index, middle, ring, pinky = up
    if not any(up):
        return "Rock"
    if all(up):
        return "Paper"
    if index and middle and not ring and not pinky:
        return "Scissors"
    return "Unknown"


def draw_text(frame, text, pos, scale, color, thickness=2):
    # black outline first, then coloured text on top, so it is readable on any background
    cv2.putText(frame, text, pos, cv2.FONT_HERSHEY_SIMPLEX,
                scale, (0, 0, 0), thickness + 3)
    cv2.putText(frame, text, pos, cv2.FONT_HERSHEY_SIMPLEX,
                scale, color, thickness)


scores = new_scores()
candidate = None
count = 0
armed = True            # ready to accept a new throw?
last_played = None
last_round = None       # (player move, computer move, result)
show_until = 0

cap = cv2.VideoCapture(0)

while True:
    ok, frame = cap.read()
    if not ok:
        break

    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    gesture = "No hand"
    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
            gesture = classify(fingers_up(hand))

    now = time.time()
    showing_result = now < show_until

    # ---------- game state ----------
    if showing_result:
        candidate = None
        count = 0
    else:
        if not armed and gesture != last_played:
            armed = True

        if armed and gesture in VALID_MOVES:
            if gesture == candidate:
                count += 1
            else:
                candidate = gesture
                count = 1

            if count == HOLD_FRAMES:
                computer, outcome = play_round(candidate, scores)
                last_round = (candidate, computer, outcome)
                last_played = candidate
                armed = False
                show_until = now + RESULT_SECONDS
                candidate = None
                count = 0
        else:
            candidate = None
            count = 0

    # ---------- drawing ----------
    draw_text(frame, gesture, (20, 50), 1.3, WHITE)

    if count > 0:
        bar = int(250 * count / HOLD_FRAMES)
        cv2.rectangle(frame, (20, 70), (270, 95), WHITE, 2)
        cv2.rectangle(frame, (20, 70), (20 + bar, 95), YELLOW, -1)

    if showing_result and last_round:
        player, computer, outcome = last_round
        draw_text(frame, "You: " + player, (20, 150), 1.1, WHITE)
        draw_text(frame, "Computer: " + computer, (20, 195), 1.1, WHITE)
        draw_text(frame, outcome, (20, 260), 1.8, RESULT_COLORS[outcome], 3)
    elif not armed:
        draw_text(frame, "Change gesture to play again", (20, 150), 0.8, YELLOW)
    elif count == 0 and gesture == "No hand":
        draw_text(frame, "Show your hand: Rock, Paper or Scissors", (20, 150), 0.8, WHITE)

    score_text = ("You " + str(scores["player"]) +
                  "  |  Computer " + str(scores["computer"]) +
                  "  |  Draws " + str(scores["draws"]))
    draw_text(frame, score_text, (20, h - 20), 0.9, WHITE)
    draw_text(frame, "R = reset   Q = quit", (w - 260, h - 20), 0.6, WHITE, 1)

    cv2.imshow("Rock Paper Scissors", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord("r"):
        scores = new_scores()

cap.release()
cv2.destroyAllWindows()