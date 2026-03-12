from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from datetime import timedelta
import random
import re

from .models import ChatMessage
from ai_engine.emotion_detection import analyze_sentiment
from ai_engine.recommendation_engine import get_recommendation
from ai_engine.stress_prediction import predict_stress_level
from safety.crisis_detection import detect_crisis

try:
    from textblob import TextBlob
    TEXTBLOB_AVAILABLE = True
except ImportError:
    TEXTBLOB_AVAILABLE = False


# Response variations to prevent repeated replies
class ResponseCache:
    def __init__(self):
        self.last_responses = {}
        self.conversation_context = {}
    
    def get_response(self, category, user):
        """Get a random response that wasn't recently used"""
        responses = RESPONSES.get(category, [])
        if not responses:
            return None
        
        key = f"{user.id}_{category}"
        recent = self.last_responses.get(key, [])
        
        available = [r for r in responses if r not in recent]
        if not available:
            available = responses
        
        choice = random.choice(available)
        
        if key not in self.last_responses:
            self.last_responses[key] = []
        self.last_responses[key] = (self.last_responses[key] + [choice])[-3:]
        
        return choice
    
    def update_context(self, user, topic):
        key = user.id
        self.conversation_context[key] = {
            'topic': topic,
            'last_update': timezone.now()
        }
    
    def get_context(self, user):
        key = user.id
        ctx = self.conversation_context.get(key)
        if ctx and (timezone.now() - ctx['last_update']) < timedelta(minutes=10):
            return ctx
        return None


response_cache = ResponseCache()


RESPONSES = {
    'greeting': [
        "Hello! How are you feeling today?",
        "Hi there! What's on your mind?",
        "Hey! It's great to see you. How are you doing?",
        "Welcome back! How have you been?",
    ],
    'positive': [
        "That's wonderful to hear! 😊 What contributed to these good feelings?",
        "I'm so glad you're feeling this way! 🌟 What made today special?",
        "It's great to hear about the positive moments! Share more if you'd like.",
        "That's really great! These moments matter. What else is going well?",
    ],
    'negative': [
        "I'm here for you. 🤗 It sounds like things have been tough. Would you like to talk about it?",
        "I hear you. Sometimes sharing what's weighing on you can help. I'm listening.",
        "I'm sorry you're going through this. Take your time - I'm here to support you.",
        "That sounds really difficult. Would you like to explore some ways to cope?",
    ],
    'neutral': [
        "I'm here to listen. Tell me more about what's on your mind.",
        "Thanks for sharing. How are you feeling about everything?",
        "I understand. What would be most helpful for you right now?",
        "I'm here to support you. What's been on your mind lately?",
    ],
    'stress': [
        "I hear you - student life can be really stressful! 🧘 Here are some things that might help:\n• Try the 4-7-8 breathing technique\n• Break tasks into smaller chunks\n• Remember: your worth isn't defined by productivity",
        "Stress is tough! Let's try this: Take a moment to breathe deeply. What feels like the biggest pressure right now?",
        "I get it - there's a lot on your plate. Would you like to try a quick grounding exercise together?",
    ],
    'anxiety': [
        "It sounds like you might be feeling anxious. 🦋 Let's try this together: 4-7-8 breathing - inhale 4s, hold 7s, exhale 8s. Repeat 3 times.",
        "Anxiety can be overwhelming. Here's a grounding technique: Name 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste.",
        "I hear you. Anxiety is tough but manageable. Would you like some coping strategies?",
    ],
    'sleep': [
        "Sleep is so important for mental health! 😴 Some tips:\n• Keep a consistent sleep schedule\n• Avoid screens 1 hour before bed\n• Create a relaxing bedtime routine",
        "Sleep affects everything! How many hours are you getting? Even small improvements can help.",
    ],
    'academic': [
        "Academic pressure is real! 📚 Remember:\n• Grades don't define your worth\n• It's okay to ask for extensions\n• Study breaks help your brain",
        "School stress is common. What specifically is worrying you?",
    ],
    'relationship': [
        "Relationships can be complicated! 💙 A few thoughts:\n• Quality over quantity\n• Setting boundaries is okay\n• Good relationships feel supportive",
        "I'm here to listen. What's going on with your relationships?",
    ],
    'lonely': [
        "Feeling lonely is hard, but you're not alone. 💙 Have you considered:\n• Joining a club or group\n• Reaching out to old friends\n• Talking to a counselor",
        "I hear you. Loneliness is tough. Would you like to talk about ways to connect with others?",
    ],
    'self_care': [
        "Self-care is so important! Here are some ideas:\n• Take a warm bath\n• Go for a walk\n• Listen to your favorite music\n• Try journaling",
        "Great that you're thinking about self-care! What activities make you feel good?",
    ],
    'default': [
        "I'm here to support you. Tell me more about what you're experiencing.",
        "I appreciate you sharing. How long have you been feeling this way?",
        "Thanks for opening up. What would be most helpful for you right now?",
    ]
}


def get_textblob_sentiment(text):
    """Get sentiment using TextBlob"""
    if not TEXTBLOB_AVAILABLE:
        return analyze_sentiment(text)
    
    try:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity  # -1 to 1
        subjectivity = blob.sentiment.subjectivity  # 0 to 1
        
        if polarity > 0.1:
            label = 'positive'
        elif polarity < -0.1:
            label = 'negative'
        else:
            label = 'neutral'
        
        return {
            'score': polarity,
            'label': label,
            'confidence': abs(polarity),
            'subjectivity': subjectivity,
            'using_textblob': True
        }
    except:
        return analyze_sentiment(text)


@login_required
def chatbot_view(request):
    """Display the AI chatbot interface."""
    messages = ChatMessage.objects.filter(student=request.user).order_by('created_at')[:50]
    return render(request, 'chatbot/chatbot.html', {
        'messages': messages,
        'textblob_available': TEXTBLOB_AVAILABLE
    })


@csrf_exempt
@login_required
def send_message(request):
    """Handle AJAX message sending to the chatbot."""
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return JsonResponse({'error': 'Empty message'}, status=400)
        
        # Check for greeting
        is_greeting = any(word in user_message.lower() for word in ['hi', 'hello', 'hey', 'howdy', 'greetings'])
        
        # Save user's message
        user_msg = ChatMessage.objects.create(
            student=request.user,
            message=user_message,
            is_bot=False
        )
        
        # Get conversation context
        context = response_cache.get_context(request.user)
        
        # Analyze sentiment using TextBlob
        sentiment = get_textblob_sentiment(user_message)
        
        # Update message with sentiment
        user_msg.sentiment = sentiment['label']
        user_msg.save()
        
        # Check for crisis keywords
        crisis_result = detect_crisis(user_message)
        
        # Determine response category based on keywords and sentiment
        category = determine_category(user_message, sentiment, crisis_result)
        
        # Update conversation context
        if category != 'greeting':
            response_cache.update_context(request.user, category)
        
        # Generate response
        response_text = generate_response(user_message, sentiment, crisis_result, category)
        
        # Save bot's response
        bot_msg = ChatMessage.objects.create(
            student=request.user,
            message=response_text,
            is_bot=True,
            sentiment=sentiment['label']
        )
        
        return JsonResponse({
            'message': response_text,
            'sentiment': sentiment,
            'crisis_detected': crisis_result['detected'],
            'crisis_resources': crisis_result.get('resources', []),
            'category': category,
            'typing': True  # Signal to show typing animation
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


def determine_category(message, sentiment, crisis_result):
    """Determine which response category to use"""
    msg_lower = message.lower()
    
    # Crisis always takes priority
    if crisis_result['detected']:
        return 'crisis'
    
    # Check for specific keywords
    keyword_categories = {
        'stress': ['stress', 'stressed', 'overwhelmed', 'pressure', 'deadline', 'exam', 'busy'],
        'anxiety': ['anxious', 'worry', 'worried', 'nervous', 'panic', 'fear', 'scared'],
        'sleep': ['sleep', 'tired', 'insomnia', 'exhausted', 'night', 'rest'],
        'academic': ['grade', 'grades', 'exam', 'test', 'homework', 'assignment', 'study', 'college', 'university'],
        'relationship': ['friend', 'friends', 'boyfriend', 'girlfriend', 'lonely', 'relationship', 'family'],
        'self_care': ['self care', 'self-care', 'relax', 'break', 'hobby', 'fun'],
    }
    
    for cat, keywords in keyword_categories.items():
        if any(kw in msg_lower for kw in keywords):
            return cat
    
    # Fall back to sentiment
    return sentiment['label']


def generate_response(message, sentiment, crisis_result, category):
    """Generate appropriate chatbot response"""
    
    # Crisis response
    if crisis_result['detected']:
        return (
            "I'm really concerned about what you're sharing. Your wellbeing matters deeply to me. "
            "Please consider reaching out for immediate support:\n\n"
            "📞 **National Suicide Prevention Lifeline**: 988 (US)\n"
            "💬 **Crisis Text Line**: Text HOME to 741741\n"
            "🌍 **IASP**: https://www.iasp.info/resources/Crisis_Centres/\n\n"
            "You don't have to face this alone. Would you like me to help you find a counselor?"
        )
    
    # Check for greeting
    is_greeting = any(word in message.lower() for word in ['hi', 'hello', 'hey', 'howdy', 'greetings', 'good morning', 'good afternoon'])
    if is_greeting and sentiment['label'] != 'negative':
        return response_cache.get_response('greeting', sentiment) or random.choice(RESPONSES['greeting'])
    
    # Get response from cache to prevent repetition
    response = response_cache.get_response(category, sentiment)
    if response:
        return response
    
    # Fallback to default
    return random.choice(RESPONSES['default'])


@login_required
def clear_chat(request):
    """Clear chat history for the current user."""
    ChatMessage.objects.filter(student=request.user).delete()
    return JsonResponse({'success': True})


def chatbot_response(request):
    """Simple chatbot response endpoint."""
    message = request.GET.get("message", "")
    
    if not message:
        return JsonResponse({"reply": "Please tell me what's on your mind."})
    
    message_lower = message.lower()
    
    # Simple keyword-based responses
    if any(word in message_lower for word in ['hello', 'hi', 'hey', 'hiya']):
        reply = "Hello! How are you feeling today?"
    elif any(word in message_lower for word in ['sad', 'depressed', 'unhappy', 'down']):
        reply = "I'm sorry you're feeling down. Would you like to talk about what's making you feel this way?"
    elif any(word in message_lower for word in ['anxious', 'worried', 'nervous', 'scared']):
        reply = "It sounds like you might be feeling anxious. Let's take a deep breath together. Inhale... exhale..."
    elif any(word in message_lower for word in ['stress', 'stressed', 'overwhelmed']):
        reply = "Stress can be tough. Remember to take breaks and be kind to yourself. What's stressing you out?"
    elif any(word in message_lower for word in ['happy', 'good', 'great', 'awesome']):
        reply = "That's wonderful to hear! What's contributing to these good feelings?"
    elif any(word in message_lower for word in ['help', 'support']):
        reply = "I'm here to support you. Would you like to speak with a counselor? I can help you book an appointment."
    elif any(word in message_lower for word in ['lonely', 'alone']):
        reply = "Feeling lonely is hard. Remember that you're not alone. Would you like to connect with others in our forum?"
    elif any(word in message_lower for word in ['suicide', 'kill myself', 'want to die', 'hurt myself']):
        reply = "I'm very concerned about you. Please reach out for immediate help: Call 988 (US) or text HOME to 741741. You're not alone."
    else:
        reply = "I'm here to listen. Tell me more about what you're going through."
    
    return JsonResponse({"reply": reply})
