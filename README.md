# State & Country Guessing Game

## Overview
A simple quiz game where players guess the displayed US state or country by typing in the correct name. 

**Features:**
* **Score Tracking:** Keeps track of your correct answers, total questions asked, and current correct answer streak.
* **Smart Randomization:** Ensures the last 5 states/countries aren't repeated back-to-back.
* **US States & World Countries:** Supports both modes (note: switching between states and countries currently requires updating the image file path directly in the code).
* 
## Why I Built This
I originally created this project to help my sister practice her US states, and added world countries so I could learn them myself.

## How to Run Locally
1. Clone or fork this repository:
   ```bash
   git clone https://github.com/aaravmhaisalkar/State-Game-Project
   ```
2. Install flask:
   ```bash
   pip install flask
   ```
3. Navigate to the project folder and run the app:
   ```bash
   python3 "flask country game.py"
   ```
4. Open `http://127.0.0.1:5000/`

## Credits
* Map silhouettes provided by [Mapsicon](https://github.com).
