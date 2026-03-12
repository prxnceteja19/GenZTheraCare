"""
Recommendation Engine Module
Suggests wellness activities based on user state.
"""

import random


# Activity recommendations
BREATHING_EXERCISES = [
    {
        'name': 'Box Breathing',
        'duration': '4 minutes',
        'description': 'Breathe in for 4 seconds, hold for 4, exhale for 4, hold for 4. Repeat 4 times.',
        'benefits': 'Reduces anxiety and promotes calm'
    },
    {
        'name': '4-7-8 Breathing',
        'duration': '3 minutes',
        'description': 'Inhale for 4 seconds, hold for 7, exhale for 8. Repeat 3 times.',
        'benefits': 'Helps with sleep and relaxation'
    },
    {
        'name': 'Deep Belly Breathing',
        'duration': '5 minutes',
        'description': 'Place hand on belly. Breathe deeply so belly rises. Exhale slowly.',
        'benefits': 'Activates relaxation response'
    }
]

MINDFULNESS_ACTIVITIES = [
    {
        'name': '5-4-3-2-1 Grounding',
        'duration': '5 minutes',
        'description': 'Notice 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste.',
        'benefits': 'Reduces anxiety and panic'
    },
    {
        'name': 'Body Scan Meditation',
        'duration': '10 minutes',
        'description': 'Close eyes and slowly scan your body from head to toe, noticing sensations.',
        'benefits': 'Releases tension and increases body awareness'
    },
    {
        'name': 'Mindful Walking',
        'duration': '15 minutes',
        'description': 'Walk slowly, focusing on each step and the sensations in your feet.',
        'benefits': 'Combines movement with mindfulness'
    }
]

SELF_CARE_ACTIVITIES = [
    {
        'name': 'Journaling Session',
        'duration': '10 minutes',
        'description': 'Write down your thoughts and feelings without judgment.',
        'benefits': 'Processes emotions and reduces stress'
    },
    {
        'name': 'Progressive Muscle Relaxation',
        'duration': '15 minutes',
        'description': 'Tense and release each muscle group, starting from toes to head.',
        'benefits': 'Releases physical tension'
    },
    {
        'name': 'Listen to Calming Music',
        'duration': '20 minutes',
        'description': 'Put on ambient sounds or nature sounds and close your eyes.',
        'benefits': 'Soothes the nervous system'
    }
]

PHYSICAL_ACTIVITIES = [
    {
        'name': 'Quick Stretching Routine',
        'duration': '10 minutes',
        'description': 'Stretch your neck, shoulders, back, and legs. Hold each stretch for 30 seconds.',
        'benefits': 'Releases muscle tension'
    },
    {
        'name': 'Dance Break',
        'duration': '5 minutes',
        'description': 'Put on your favorite upbeat song and dance freely!',
        'benefits': 'Boosts mood and energy'
    },
    {
        'name': 'Short Walk',
        'duration': '15-20 minutes',
        'description': 'Take a walk outside, focusing on your surroundings.',
        'benefits': 'Clears mind and improves mood'
    }
]


def get_recommendation(sentiment_score=None, activity_type=None):
    """
    Get personalized wellness recommendations.
    
    Args:
        sentiment_score: float (-1 to 1), negative means distressed
        activity_type: str or None, preferred type of activity
        
    Returns:
        str: A recommendation message
    """
    if activity_type is None:
        # Suggest based on sentiment
        if sentiment_score and sentiment_score < -0.3:
            return get_distressed_recommendation()
        elif sentiment_score and sentiment_score > 0.3:
            return get_positive_recommendation()
        else:
            return get_neutral_recommendation()
    
    return get_activity_by_type(activity_type)


def get_distressed_recommendation():
    """
    Get recommendation for distressed users.
    """
    exercise = random.choice(BREATHING_EXERCISES)
    return (
        f"Take a moment for yourself with {exercise['name']} ({exercise['duration']}): "
        f"{exercise['description']} "
        f"This can help {exercise['benefits'].lower()}."
    )


def get_positive_recommendation():
    """
    Get recommendation for positive users.
    """
    activity = random.choice(SELF_CARE_ACTIVITIES)
    return (
        f"Great to hear you're feeling good! {activity['name']} ({activity['duration']}): "
        f"{activity['description']} "
        f"This can help maintain your positive state."
    )


def get_neutral_recommendation():
    """
    Get recommendation for neutral users.
    """
    activity = random.choice(MINDFULNESS_ACTIVITIES)
    return (
        f"Try this mindfulness activity: {activity['name']} ({activity['duration']}): "
        f"{activity['description']} "
        f"It can help {activity['benefits'].lower()}."
    )


def get_activity_by_type(activity_type):
    """
    Get a specific type of activity.
    """
    activities = {
        'breathing': BREATHING_EXERCISES,
        'mindfulness': MINDFULNESS_ACTIVITIES,
        'self_care': SELF_CARE_ACTIVITIES,
        'physical': PHYSICAL_ACTIVITIES
    }
    
    if activity_type not in activities:
        activity_type = 'breathing'
    
    activity = random.choice(activities[activity_type])
    return (
        f"{activity['name']} ({activity['duration']}): "
        f"{activity['description']} "
        f"Benefits: {activity['benefits']}."
    )


def get_all_recommendations():
    """
    Get all available recommendations.
    """
    return {
        'breathing': BREATHING_EXERCISES,
        'mindfulness': MINDFULNESS_ACTIVITIES,
        'self_care': SELF_CARE_ACTIVITIES,
        'physical': PHYSICAL_ACTIVITIES
    }
