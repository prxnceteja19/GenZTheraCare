from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg, Q
from django.utils import timezone
from datetime import timedelta
import json

from mood.models import MoodEntry
from chatbot.models import ChatMessage
from forum.models import Post, Comment
from counseling.models import Appointment
from ai_engine.stress_prediction import predict_stress_level


@login_required
def analytics_dashboard(request):
    """
    Display student mental health analytics dashboard.
    """
    student = request.user
    now = timezone.now()
    week_ago = now - timedelta(days=7)
    month_ago = now - timedelta(days=30)
    
    # Get mood data for charts
    mood_entries = MoodEntry.objects.filter(student=student)
    recent_moods = mood_entries.filter(created_at__gte=week_ago).order_by('created_at')
    
    # Mood distribution
    mood_distribution = mood_entries.values('mood').annotate(count=Count('id'))
    mood_dist_dict = {item['mood']: item['count'] for item in mood_distribution}
    
    # Weekly mood trend (last 7 days)
    weekly_moods = []
    for i in range(6, -1, -1):
        day = now - timedelta(days=i)
        day_start = day.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)
        
        day_entries = recent_moods.filter(created_at__gte=day_start, created_at__lt=day_end)
        if day_entries.exists():
            avg_sentiment = day_entries.aggregate(Avg('sentiment_score'))['sentiment_score__avg'] or 0
        else:
            avg_sentiment = None
        
        weekly_moods.append({
            'date': day.strftime('%Y-%m-%d'),
            'day': day.strftime('%a'),
            'sentiment': round(avg_sentiment, 2) if avg_sentiment else None,
            'count': day_entries.count()
        })
    
    # Chat activity
    chat_messages = ChatMessage.objects.filter(student=student)
    chat_count = chat_messages.count()
    recent_chats = chat_messages.filter(created_at__gte=week_ago).count()
    
    # Forum activity
    forum_posts = Post.objects.filter(author=student)
    forum_comments = Comment.objects.filter(user=student)
    
    # Appointments
    appointments = Appointment.objects.filter(student=student)
    upcoming_appointments = appointments.filter(status='scheduled', date__gte=now.date())
    completed_appointments = appointments.filter(status='completed')
    
    # AI-powered insights
    stress_prediction = predict_stress_level(student)
    
    # Calculate wellness score (0-100)
    wellness_score = calculate_wellness_score(
        mood_entries=mood_entries,
        chat_messages=chat_messages,
        forum_posts=forum_posts,
        appointments=appointments
    )
    
    context = {
        'mood_distribution': mood_dist_dict,
        'weekly_moods': json.dumps(weekly_moods),
        'chat_count': chat_count,
        'recent_chats': recent_chats,
        'forum_posts_count': forum_posts.count(),
        'forum_comments_count': forum_comments.count(),
        'upcoming_appointments': upcoming_appointments[:3],
        'completed_appointments': completed_appointments.count(),
        'stress_prediction': stress_prediction,
        'wellness_score': wellness_score,
        'total_mood_entries': mood_entries.count(),
        'recent_mood': recent_moods.first(),
    }
    
    return render(request, 'analytics/dashboard.html', context)


def calculate_wellness_score(mood_entries, chat_messages, forum_posts, appointments):
    """
    Calculate overall wellness score based on various factors.
    """
    score = 50  # Base score
    
    # Mood contribution (30 points max)
    if mood_entries.exists():
        avg_sentiment = mood_entries.aggregate(Avg('sentiment_score'))['sentiment_score__avg'] or 0
        mood_score = (avg_sentiment + 1) * 15  # Convert -1 to 1 to 0-30
        score += mood_score
    
    # Engagement contribution (20 points max)
    total_engagement = chat_messages.count() + forum_posts.count()
    if total_engagement > 0:
        engagement_score = min(total_engagement * 2, 20)
        score += engagement_score
    
    # Help-seeking behavior (20 points max)
    completed_appointments = appointments.filter(status='completed').count()
    if completed_appointments > 0:
        score += min(completed_appointments * 5, 20)
    
    # Consistency bonus (10 points max)
    recent_entries = mood_entries.filter(created_at__gte=timezone.now() - timedelta(days=7))
    if recent_entries.count() >= 5:
        score += 10
    
    return min(int(score), 100)


@login_required
def mood_insights(request):
    """
    Display detailed mood insights and trends.
    """
    student = request.user
    now = timezone.now()
    month_ago = now - timedelta(days=30)
    
    moods = MoodEntry.objects.filter(student=student, created_at__gte=month_ago).order_by('created_at')
    
    # Group by day
    daily_moods = {}
    for mood in moods:
        day = mood.created_at.strftime('%Y-%m-%d')
        if day not in daily_moods:
            daily_moods[day] = []
        daily_moods[day].append(mood)
    
    # Calculate daily averages
    daily_data = []
    for day, entries in daily_moods.items():
        avg_sentiment = sum(e.sentiment_score or 0 for e in entries) / len(entries)
        most_common = max(set(e.mood for e in entries), key=lambda m: sum(1 for e in entries if e.mood == m))
        daily_data.append({
            'date': day,
            'sentiment': round(avg_sentiment, 2),
            'count': len(entries),
            'primary_mood': most_common
        })
    
    return render(request, 'analytics/mood_insights.html', {
        'daily_data': daily_data,
        'total_entries': len(moods),
    })
