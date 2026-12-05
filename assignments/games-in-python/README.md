
# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create a Python program that prepares a hidden word and an initial game state for the player.

#### Requirements
Completed program should:

- Store at least 10 words in a predefined list.
- Randomly select one word from the list for each game.
- Give the player 6 incorrect guesses before the game ends.
- Display the hidden word with an underscore for each unguessed letter.
- Display the number of guesses remaining before each guess.

### 🛠️ Implement Guessing and Game Results

#### Description
Add an input loop that accepts letter guesses, updates the displayed word, and determines whether the player wins or loses.

#### Requirements
Completed program should:

- Prompt the player to enter one letter at a time.
- Convert guesses to lowercase and ignore case differences.
- Reveal every occurrence of a correctly guessed letter.
- Show all incorrectly guessed letters and reduce the guesses remaining for each incorrect guess.
- End when every letter in the word is revealed or no guesses remain.
- Display a clear winning message containing the word or a clear losing message containing the word.
- Example progress:
  ```text
  Word: p _ t h _ n
  Incorrect guesses: a, e
  Guesses remaining: 4
  ```
