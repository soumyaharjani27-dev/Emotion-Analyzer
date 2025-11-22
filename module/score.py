def analyzewords(words):
    scores = {
        # +3 Very Positive
        "love": 3, "amazing": 3, "awesome": 3, "fantastic": 3, "perfect": 3,
        "thrilled": 3, "excited": 3, "wonderful": 3, "adore": 3, "grateful": 3,
        "blessed": 3, "yay": 3, "woohoo": 3, "😂": 3, "😍": 3, "❤️": 3,
        
        # +2 Positive / Warm
        "great": 2, "good": 2, "nice": 2, "happy": 2, "cool": 2, "thanks": 2,
        "thank you": 2, "lovely": 2, "beautiful": 2, "sweet": 2, "kind": 2,
        "proud": 2, "excited": 2, "fine": 2, "alright": 2, "😊": 2, "👍": 2,

        # +1 Slightly Positive
        "yeah": 1, "yes": 1, "sure": 1, "okay": 1, "ok": 1, "interesting": 1,
        "cute": 1, "pretty": 1, "decent": 1, "hmm": 1,

        # 0 Neutral
        "whatever": 0, "maybe": 0, "perhaps": 0, "idk": 0, "dunno": 0,
        "oh": 0, "ah": 0, "right": 0, "true": 0, "understood": 0,
        "got it": 0, "fine": 0,

        # -1 Slightly Negative
        "meh": -1, "later": -1, "um": -1, "uh": -1, "not sure": -1,
        "kinda": -1, "sort of": -1, "busy": -1, "tired": -1,

        # -2 Sad / Down
        "sad": -2, "upset": -2, "down": -2, "depressed": -2,
        "lonely": -2, "hurt": -2, "miss you": -2, "unhappy": -2,
        "disappointed": -2, "heartbroken": -2, "sigh": -2, "💔": -2, "😔": -2,

        # -3 Very Sad
        "devastated": -3, "miserable": -3, "hopeless": -3, "broken": -3,
        "crying": -3, "lost": -3, "empty": -3, "numb": -3,

        # -2 Angry
        "angry": -2, "mad": -2, "pissed": -2, "hate": -2, "annoyed": -2,
        "irritated": -2, "stupid": -2, "idiot": -2, "damn": -2, "ugh": -2,
        "wtf": -2, "seriously": -2, "bullshit": -2, "shut up": -2,
        "go away": -2,

        # -3 Very Angry
        "furious": -3, "enraged": -3, "livid": -3, "hate you": -3,
        "die": -3, "kill": -3, "fuck off": -3, "bitch": -3,
        "motherfucker": -3, "🤬": -3,

        # Sarcastic / Passive Aggressive (-1 to -2)
        "wow": -1, "yeah right": -2, "thanks a lot": -2, "great": -1,
        "perfect": -1, "🙄": -2, "😒": -2,

        # Dismissive / Cold (-1)
        "don't care": -1, "not my problem": -1, "leave me alone": -1,
        "bye": -1, "k": -1, "lol": -1,

        # Anxious / Worried (-1 to -2)
        "worried": -1, "nervous": -1, "scared": -1, "stressed": -1,
        "panic": -2, "afraid": -2, "please no": -2,

        # Confused (-1)
        "huh": -1, "what": -1, "confused": -1, "wait": -1, "🤔": -1
    }
    total=0
    match=[]
    for i in words:
        if i in scores:
            total+= scores[i]
            match.append((i,scores[i]))
    return total,match