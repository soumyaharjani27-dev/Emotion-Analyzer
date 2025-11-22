Emotion Analyzer 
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


#Problem:
Words we use tell us how we feel at the moment and today's world is a tech world, hence online chats play a very important role in it. In online chats seeing one's expressions to understand their feeling is not possible and there comes the role of our "Emotion Analyzer" which by seeing the text messages analyzes the score of how the person is feeling.
#Scope:
Analyze short messages and return an "emotional temperature" with automatic logging.
Can be also integrated with social media apps to increase its efficiency in future.
#Target Users:
All the Young Generations, Students, Professionals, Families
#Modules Used:
1. Text Processing (module/processing.py) - cleaning & tokenizing
2. Scoring Engine (module/score.py) - keyword scoring and matched words
3. Result Logger (module/result.py) - auto-save timestamped results to alldata/result.csv
