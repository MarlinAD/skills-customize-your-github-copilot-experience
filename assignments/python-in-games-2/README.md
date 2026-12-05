# 📘 Assignment: Auto-Scrolling Jump Game

## 🎯 Objective

Build a simple 2D game in Python with Pygame where the player jumps over obstacles that scroll across the screen. Complete the project individually; plan for about one week.

## 📝 Tasks

### 🛠️ Set Up the Game Window

#### Description
Create the game window, draw the player and ground, and set up a game loop that keeps the window responsive.

#### Requirements
Completed program should:

- Install and use Pygame.
- Open a window that is 800 pixels wide and 400 pixels high.
- Draw a player and a ground line in the window.
- Keep the window open until the player chooses to quit.
- Update the display at a consistent frame rate.

### 🛠️ Add Jumping and Scrolling Obstacles

#### Description
Make the player jump with the Space key while obstacles move automatically from the right side of the screen toward the player.

#### Requirements
Completed program should:

- Start a jump when the player presses Space while standing on the ground.
- Use gravity to bring the player back down and prevent jumping again before landing.
- Move obstacles from right to left without requiring player input.
- Create a new obstacle after the previous one leaves the screen.
- Continue updating and drawing the game while it runs.

### 🛠️ Add Collision and Scoring

#### Description
Track how well the player avoids obstacles and end the round when the player collides with one.

#### Requirements
Completed program should:

- Detect when the player collides with an obstacle.
- End the round and display a clear Game Over message after a collision.
- Increase and display the score when the player successfully passes an obstacle.
- Allow the player to restart the game or quit after the round ends.
