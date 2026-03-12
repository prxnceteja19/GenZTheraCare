"""
Emotion Detection Module
Uses simple keyword-based sentiment analysis to detect emotions.
"""

import re
from collections import Counter


# Emotion keywords dictionary
POSITIVE_WORDS = [
    'happy', 'joy', 'excited', 'great', 'wonderful', 'amazing', 'love', 'loving',
    'fantastic', 'excellent', 'good', 'best', 'awesome', 'brilliant', 'beautiful',
    'grateful', 'thankful', 'blessed', 'cheerful', 'delighted', 'pleased', 'content',
    'proud', 'confident', 'hopeful', 'optimistic', 'peaceful', 'calm', 'relaxed',
    'energetic', 'motivated', 'inspired', 'accomplished', 'successful', 'fulfilled'
]

NEGATIVE_WORDS = [
    'sad', 'unhappy', 'depressed', 'miserable', 'terrible', 'awful', 'horrible',
    'hate', 'angry', 'frustrated', 'annoyed', 'irritated', 'disappointed', 'hurt',
    'painful', 'devastated', 'heartbroken', 'lonely', 'isolated', 'hopeless',
    'worthless', 'useless', 'helpless', 'overwhelmed', 'stressed', 'anxious',
    'worried', 'scared', 'afraid', 'fearful', 'panic', 'nervous', 'tense',
    'exhausted', 'tired', 'drained', 'burned out', 'lost', 'confused'
]

INTENSIFIERS = [
    'very', 'really', 'extremely', 'absolutely', 'totally', 'completely',
    'so', 'incredibly', 'deeply', 'highly'
]

NEGATORS = [
    'not', "n't", 'never', 'no', 'neither', 'nor', 'none', 'nothing'
]


def analyze_sentiment(text):
    """
    Analyze the sentiment of text and return a score.
    
    Args:
        text: String to analyze
        
    Returns:
        dict: {
            'score': float (-1 to 1),
            'label': str ('positive', 'negative', 'neutral'),
            'confidence': float (0 to 1),
            'emotions': list of detected emotions
        }
    """
    if not text:
        return {'score': 0, 'label': 'neutral', 'confidence': 0, 'emotions': []}
    
    text_lower = text.lower()
    words = re.findall(r'\b\w+\b', text_lower)
    
    # Count positive and negative words
    pos_count = 0
    neg_count = 0
    
    intensifier_active = False
    negation_active = False
    
    emotions_detected = []
    
    for i, word in enumerate(words):
        # Check for negators
        if word in NEGATORS:
            negation_active = True
            continue
        
        # Check for intensifiers
        if word in INTENSIFIERS:
            intensifier_active = True
            continue
        
        # Score with modifiers
        modifier = 1.5 if intensifier_active else 1.0
        if negation_active:
            modifier *= -1
        
        if word in POSITIVE_WORDS:
            pos_count += modifier
            if 'joy' in emotions_detected or 'happy' in emotions_detected:
                pass
            else:
                emotions_detected.append('happy')
        elif word in NEGATIVE_WORDS:
            neg_count += modifier
            if word in ['sad', 'depressed']:
                emotions_detected.append('sad')
            elif word in ['anxious', 'worried', 'panic']:
                emotions_detected.append('anxious')
            elif word in ['angry', 'frustrated']:
                emotions_detected.append('angry')
            elif word in ['stressed', 'overwhelmed']:
                emotions_detected.append('stressed')
        
        # Reset modifiers
        intensifier_active = False
        negation_active = False
    
    # Calculate overall sentiment score
    total = pos_count + neg_count
    if total == 0:
        score = 0
    else:
        score = (pos_count - neg_count) / (abs(pos_count) + abs(neg_count))
    
    # Normalize to -1 to 1 range
    score = max(-1, min(1, score))
    
    # Determine label
    if score > 0.2:
        label = 'positive'
    elif score < -0.2:
        label = 'negative'
    else:
        label = 'neutral'
    
    # Calculate confidence
    confidence = min(1.0, (abs(pos_count) + abs(neg_count)) / 5)
    
    return {
        'score': score,
        'label': label,
        'confidence': confidence,
        'emotions': list(set(emotions_detected))[:3]
    }


def detect_mood_from_text(text):
    """
    Detect mood category from text.
    
    Returns:
        str: One of 'happy', 'neutral', 'sad', 'anxious'
    """
    sentiment = analyze_sentiment(text)
    
    if sentiment['label'] == 'positive':
        return 'happy'
    elif sentiment['label'] == 'negative':
        # Check for anxiety indicators
        text_lower = text.lower()
        if any(word in text_lower for word in ['anxious', 'worried', 'panic', 'nervous', 'scared']):
            return 'anxious'
        return 'sad'
    else:
        return 'neutral'


def get_sentiment_trend(scores):
    """
    Analyze a list of sentiment scores to determine trend.
    
    Args:
        scores: List of sentiment scores
        
    Returns:
        str: 'improving', 'declining', or 'stable'
    """
    if len(scores) < 2:
        return 'stable'
    
    # Simple linear regression
    n = len(scores)
    x_mean = (n - 1) / 2
    y_mean = sum(scores) / n
    
    numerator = sum((i - x_mean) * (scores[i] - y_mean) for i in range(n))
    denominator = sum((i - x_mean) ** 2 for i in range(n))
    
    if denominator == 0:
        return 'stable'
    
    slope = numerator / denominator
    
    if slope > 0.1:
        return 'improving'
    elif slope < -0.1:
        return 'declining'
    return 'stable'
