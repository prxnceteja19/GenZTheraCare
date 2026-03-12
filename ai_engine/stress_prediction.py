"""
Stress Prediction Module
Predicts stress levels based on mood history and chat sentiment.
"""

from django.utils import timezone
from datetime import timedelta
from django.db.models import Avg


def predict_stress_level(student):
    """
    Predict current stress level for a student.
    
    Args:
        student: User object
        
    Returns:
        dict: {
            'level': int (1-10),
            'trend': str ('increasing', 'decreasing', 'stable'),
            'factors': list of contributing factors,
            'recommendation': str
        }
    """
    from mood.models import MoodEntry
    from chatbot.models import ChatMessage
    
    now = timezone.now()
    week_ago = now - timedelta(days=7)
    
    # Get mood entries from last week
    recent_moods = MoodEntry.objects.filter(
        student=student,
        created_at__gte=week_ago
    ).order_by('created_at')
    
    # Get chat messages from last week
    recent_chats = ChatMessage.objects.filter(
        student=student,
        is_bot=False,
        created_at__gte=week_ago
    )
    
    factors = []
    stress_score = 5  # Base score
    
    # Analyze mood patterns
    if recent_moods.exists():
        # Count negative moods
        anxious_count = recent_moods.filter(mood='anxious').count()
        sad_count = recent_moods.filter(mood='sad').count()
        
        # Calculate average sentiment
        avg_sentiment = recent_moods.aggregate(Avg('sentiment_score'))['sentiment_score__avg'] or 0
        
        if anxious_count > 2:
            factors.append('Frequent anxiety reported')
            stress_score += 2
        if sad_count > 2:
            factors.append('Frequent sadness reported')
            stress_score += 1.5
        if avg_sentiment < -0.3:
            factors.append('Declining emotional trend')
            stress_score += 1.5
        
        # Check for improvement
        if recent_moods.count() >= 5:
            first_half = recent_moods[:recent_moods.count() // 2]
            second_half = recent_moods[recent_moods.count() // 2:]
            
            first_avg = first_half.aggregate(Avg('sentiment_score'))['sentiment_score__avg'] or 0
            second_avg = second_half.aggregate(Avg('sentiment_score'))['sentiment_score__avg'] or 0
            
            if second_avg > first_avg + 0.2:
                trend = 'decreasing'
                stress_score -= 1
            elif second_avg < first_avg - 0.2:
                trend = 'increasing'
                stress_score += 1
            else:
                trend = 'stable'
        else:
            trend = 'stable'
    else:
        trend = 'stable'
    
    # Analyze chat patterns
    if recent_chats.exists():
        negative_chats = recent_chats.filter(sentiment='negative').count()
        
        if negative_chats > 3:
            factors.append('Negative sentiment in conversations')
            stress_score += 1
        
        # High frequency of late-night chats
        late_night = recent_chats.filter(
            created_at__hour__gte=23
        ).count() + recent_chats.filter(
            created_at__hour__lt=5
        ).count()
        
        if late_night > 2:
            factors.append('Late-night activity patterns')
            stress_score += 1
    
    # Check self-reported stress level
    if student.stress_level:
        # Weight self-reported more heavily
        stress_score = (stress_score + student.stress_level) / 2
    
    # Clamp to 1-10 range
    stress_level = max(1, min(10, int(stress_score)))
    
    # Generate recommendation
    if stress_level >= 8:
        recommendation = (
            "Your stress indicators are high. Consider speaking with a counselor "
            "and practicing daily relaxation techniques."
        )
    elif stress_level >= 6:
        recommendation = (
            "Your stress level is moderate. Try incorporating stress management "
            "activities like deep breathing or short walks."
        )
    else:
        recommendation = (
            "Your stress levels appear manageable. Keep up your healthy habits!"
        )
    
    return {
        'level': stress_level,
        'trend': trend,
        'factors': factors[:3],
        'recommendation': recommendation
    }


def get_risk_score(student):
    """
    Calculate overall risk score for a student.
    
    Returns:
        dict: {
            'score': int (0-100),
            'level': str ('low', 'moderate', 'high'),
            'triggers': list
        }
    """
    from mood.models import MoodEntry
    from chatbot.models import ChatMessage
    from safety.crisis_detection import detect_crisis
    
    now = timezone.now()
    month_ago = now - timedelta(days=30)
    
    triggers = []
    risk_score = 0
    
    # Check mood trends
    recent_moods = MoodEntry.objects.filter(
        student=student,
        created_at__gte=month_ago
    )
    
    if recent_moods.exists():
        sad_count = recent_moods.filter(mood='sad').count()
        anxious_count = recent_moods.filter(mood='anxious').count()
        
        if sad_count > 10:
            risk_score += 20
            triggers.append('Persistent sadness')
        if anxious_count > 10:
            risk_score += 15
            triggers.append('Frequent anxiety')
    
    # Check chat for concerning content
    recent_chats = ChatMessage.objects.filter(
        student=student,
        is_bot=False,
        created_at__gte=month_ago
    )
    
    for chat in recent_chats:
        crisis = detect_crisis(chat.message)
        if crisis['detected']:
            risk_score += 30
            triggers.append(f"Crisis keywords detected: {crisis['matched_keywords']}")
            break
    
    # Clamp score
    risk_score = min(100, risk_score)
    
    if risk_score >= 50:
        level = 'high'
    elif risk_score >= 25:
        level = 'moderate'
    else:
        level = 'low'
    
    return {
        'score': risk_score,
        'level': level,
        'triggers': triggers[:3]
    }
