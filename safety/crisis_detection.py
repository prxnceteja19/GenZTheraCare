"""
Crisis detection module for identifying students in crisis.
"""

# Crisis keywords that trigger alerts
CRISIS_KEYWORDS = [
    'suicide', 'suicidal', 'kill myself', 'end my life', 'want to die',
    'can\'t go on', 'better off dead', 'no point in living',
    'hopeless', 'worthless', 'can\'t live', 'don\'t want to exist',
    'hurt myself', 'self harm', 'cut myself', 'harm myself',
    'overdose', 'kill me', 'end it all', 'final solution',
]

# Moderate concern keywords
CONCERN_KEYWORDS = [
    'depressed', 'empty', 'numb', 'alone', 'lonely', 'isolated',
    'no reason to live', 'burden', 'tired of everything',
    'nothing matters', 'give up', 'stop trying',
]


def detect_crisis(text):
    """
    Analyze text for crisis keywords.
    
    Returns:
        dict: {
            'detected': bool,
            'severity': str ('none', 'concern', 'critical'),
            'resources': list of crisis resources
        }
    """
    text_lower = text.lower()
    
    # Check for critical crisis keywords
    critical_matches = [kw for kw in CRISIS_KEYWORDS if kw in text_lower]
    
    # Check for moderate concern keywords
    concern_matches = [kw for kw in CONCERN_KEYWORDS if kw in text_lower]
    
    if critical_matches:
        return {
            'detected': True,
            'severity': 'critical',
            'matched_keywords': critical_matches,
            'resources': get_crisis_resources()
        }
    
    elif concern_matches:
        return {
            'detected': True,
            'severity': 'concern',
            'matched_keywords': concern_matches,
            'resources': get_support_resources()
        }
    
    return {
        'detected': False,
        'severity': 'none',
        'matched_keywords': [],
        'resources': []
    }


def get_crisis_resources():
    """
    Return list of crisis helpline resources.
    """
    return [
        {
            'name': 'National Suicide Prevention Lifeline',
            'phone': '988',
            'description': '24/7, free and confidential support',
            'website': 'https://988lifeline.org'
        },
        {
            'name': 'Crisis Text Line',
            'phone': 'Text HOME to 741741',
            'description': '24/7 crisis support via text',
            'website': 'https://www.crisistextline.org'
        },
        {
            'name': 'International Association for Suicide Prevention',
            'phone': 'Various',
            'description': 'Crisis centers worldwide',
            'website': 'https://www.iasp.info/resources/Crisis_Centres/'
        },
        {
            'name': 'The Trevor Project',
            'phone': '1-866-488-7386',
            'description': 'LGBTQ+ youth crisis support',
            'website': 'https://www.thetrevorproject.org'
        }
    ]


def get_support_resources():
    """
    Return list of general support resources.
    """
    return [
        {
            'name': 'Talk with Someone',
            'phone': '',
            'description': 'Consider reaching out to a counselor or trusted person',
            'website': ''
        },
        {
            'name': 'Grounding Techniques',
            'phone': '',
            'description': 'Try the 5-4-3-2-1 technique: 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste',
            'website': ''
        }
    ]
