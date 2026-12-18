# Aces Up Solitaire

A graphical Python version of the Aces Up solitaire card game, built for CSC-201 (Programming Project 4).

## How the game works
The game has four tableaus, a stock pile, and a foundation pile. The goal is to move every card to the foundation except the four aces, leaving one ace in each tableau.

- Only the top card of a tableau can be moved to the foundation, and only when the top card of another tableau has the same suit and a higher rank.
- If a tableau is empty, the top card of another tableau can be moved into it.
- If no move is possible, click the stock pile to deal one card to each tableau.
- You earn one point each time a card moves to the foundation or an ace moves to an empty tableau.

## Features
- Clickable graphical window with a Start button that turns into a Quit button
- Cards dealt from the stock pile to the four tableaus
- Rule enforcement for moves to the foundation and to empty tableaus
- Live score display
- Flashing "Winner!" or "Loser :(" message at the end of the game

## Project structure
- `aces_up_solitaire.py` - main program that runs the game
- `board.py` - the AcesUpBoard class that manages the cards and moves
- `deck.py` - deck and card classes
- `button.py` - clickable button class
- `graphics.py` - graphics library used to draw the window

## How to run
1. Install Python 3.
2. Download or clone this repository.
3. Keep all files in the same folder.
4. Run:

   python aces_up_solitaire.py

5. Click Start to begin, click cards to play, and click Quit to end the game.

## What I learned
- Using classes and objects to manage game state
- Building a graphical interface with mouse-click events
- Enforcing game rules with conditions and loops
- Tracking score and detecting a win or loss

*Created for CSC-201.*
