# --------------------------------------------------------------
# DODGE THE ROCKS
# A simple text game to practice while loops, conditionals, and variables.
# You’ll move your character left or right to dodge falling rocks.
# --------------------------------------------------------------

import random
import time

# --------------------------------------------------------------
# 1️⃣ GAME INTRO
# --------------------------------------------------------------
print("🌑 Welcome to DODGE THE ROCKS!")
print("Avoid the falling rocks as long as you can!")
print("Use 'L' to move left, 'R' to move right, and 'Q' to quit.\n")

# --------------------------------------------------------------
# 2️⃣ SETUP GAME VARIABLES
# --------------------------------------------------------------

player_position = 3
score = 0
speed = 1.0
streak = 0
game_running = True

# --------------------------------------------------------------
# 3️⃣ MAIN GAME LOOP
# --------------------------------------------------------------
while True:

    rock_position = random.randint(1, 5)
    print(f"Rock is falling in lane {rock_position}")
    print(f"The player is in lane {rock_position} and the score is {score}"


    move = input("Move (L/R/Q): ").strip().upper()

    if move ==  "Q":
        print("You quit the game!")
        break

    # ----------------------------------------------------------
    # 5️⃣ MOVEMENT LOGIC
    # ----------------------------------------------------------
  if move == "L" or move == "R":
  elif move == "L":
  player_position -= 5


    # ----------------------------------------------------------
    # 6️⃣ COLLISION DETECTION
    # ----------------------------------------------------------
   if player_position == rock_position print("Hit and break")
  elif print("You dodged the rock!")

    # ----------------------------------------------------------
    # 7️⃣ SPEED INCREASE (DIFFICULTY)
    # ----------------------------------------------------------

    # TODO 13: Every 5 points, reduce speed by 0.1 (but not below 0.2).
    print("the rocks are falling faster!")

    # ----------------------------------------------------------
    # 8️⃣ BONUS SYSTEM
    # ----------------------------------------------------------
   if streak == 3: print("DODGE STREAK!")


    # ----------------------------------------------------------
    # 9️⃣ VISUALIZATION (OPTIONAL)
    # ----------------------------------------------------------
print(f"[1][2][3][4][5]")
print(f"Rock in {rock_position} | Player in {player_position}")

    # ----------------------------------------------------------
    # 🔟 DELAY BETWEEN ROUNDS
    # ----------------------------------------------------------
    time.sleep(speed)

# --------------------------------------------------------------
# 11️⃣ GAME OVER MESSAGE
# --------------------------------------------------------------
print(f"Game Over! Your final score was {score}")
print("Thanks for playing DODGE THE ROCKS!")