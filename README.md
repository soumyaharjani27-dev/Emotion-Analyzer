## Functional Requirements

1. **Text Processing Module**
   - Takes input message
   - Converts to lowercase
   - Removes symbols and punctuation
   - Splits message into clean word list

2. **Emotion Scoring Module**
   - Matches words with an emotion dictionary
   - Calculates total emotional score
   - Identifies matched emotional keywords

3. **Result Logging Module**
   - Automatically saves timestamp, original message, and score
   - Stores results in `alldata/result.csv`
   - Stores data in UTF-8 format (supports emojis)

## Non-Functional Requirements

1. **Usability**  
   - Simple command-line interface with clear options and outputs.

2. **Reliability**  
   - Results are automatically saved without user interaction.
   - Works consistently for any type of input.

3. **Maintainability**  
   - Code is divided into separate modules: processing, scoring, result saving.

4. **Performance**  
   - Keyword-based method ensures fast analysis with no delay.

5. **Portability**  
   - Can run on Windows, macOS, and Linux (only Python required).

6. **Error Handling**  
   - Handles invalid choices and unexpected inputs gracefully.

# Digital Emotional Temperature Checker (Emotion Analyzer)

This project is a simple Python-based tool that analyzes the emotional tone of any text message.  
It processes the message, identifies emotional keywords, calculates an emotional score, and automatically saves the result in a CSV file.

---

## 1. Project Overview

In daily communication, people often misinterpret the emotion behind text messages.  
This project helps identify whether a message is positive, neutral, or negative based on keywords.

The project uses three modules:
1. Text Processing
2. Emotion Scoring
3. Automatic Result Logging

---

## 2. Features

- Converts message to lowercase and removes punctuation  
- Splits text into clean words  
- Matches words with an emotional dictionary  
- Calculates an emotional score  
- Automatically saves timestamp, message, and score to `alldata/result.csv`  
- Simple command-line interface  

---

## 3. Technologies Used

- Python 3  
- Built-in modules: `csv`, `datetime`  
- VS Code for development  
