# mood_classifier.py
import re

mood_keywords = {
    'Happy': ['happy', 'smile', 'joy', 'good', 'beautiful', 'sunshine', 'dance', 'celebrate', 'fun', 'amazing', 'wonderful', 'perfect', 'great'],
    'Sad': ['sad', 'cry', 'tears', 'alone', 'miss', 'broken', 'pain', 'heartbreak', 'sorry', 'hurt', 'lonely', 'empty', 'lost'],
    'Energetic': ['fight', 'strong', 'power', 'energy', 'fire', 'rise', 'win', 'champion', 'go', 'move', 'run', 'jump', 'dance', 'party'],
    'Romantic': ['love', 'heart', 'kiss', 'baby', 'hold', 'touch', 'darling', 'forever', 'sweet', 'beautiful', 'night', 'dream', 'angel']
}

def clean_lyrics(text):
    if not text:
        return ""
    text = str(text).lower()
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\d+', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def classify_mood(lyrics):
    lyrics = clean_lyrics(lyrics)
    words = lyrics.split()
    
    mood_scores = {'Happy': 0, 'Sad': 0, 'Energetic': 0, 'Romantic': 0}
    
    for word in words:
        for mood, keywords in mood_keywords.items():
            if word in keywords:
                mood_scores[mood] += 1
    
    if max(mood_scores.values()) == 0:
        return 'Neutral', mood_scores
    else:
        predicted_mood = max(mood_scores.items(), key=lambda x: x[1])[0]
        return predicted_mood, mood_scores

# Test
if __name__ == "__main__":
    test_lyrics = "is it too late now to say sorry"
    mood, scores = classify_mood(test_lyrics)
    print(f"Test: {test_lyrics}")
    print(f"Result: {mood}")
    print(f"Scores: {scores}")