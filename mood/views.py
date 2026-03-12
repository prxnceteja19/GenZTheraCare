from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Count
from .models import MoodEntry
from .forms import MoodEntryForm
from ai_engine.emotion_detection import analyze_sentiment


@login_required
def mood_tracker(request):
    """
    Display mood tracking page with form and history.
    """
    entries = MoodEntry.objects.filter(student=request.user)[:30]
    form = MoodEntryForm()
    
    # Get mood counts for distribution chart
    moods = MoodEntry.objects.filter(student=request.user)
    happy = moods.filter(mood="happy").count()
    neutral = moods.filter(mood="neutral").count()
    sad = moods.filter(mood="sad").count()
    anxious = moods.filter(mood="anxious").count()
    
    context = {
        'entries': entries,
        'form': form,
        'happy': happy,
        'neutral': neutral,
        'sad': sad,
        'anxious': anxious,
    }
    return render(request, 'mood/mood_tracker.html', context)


@login_required
def log_mood(request):
    """
    Handle mood logging with AI sentiment analysis.
    """
    if request.method == 'POST':
        form = MoodEntryForm(request.POST)
        if form.is_valid():
            mood_entry = form.save(commit=False)
            mood_entry.student = request.user
            
            # Analyze sentiment from notes using AI
            if mood_entry.notes:
                sentiment = analyze_sentiment(mood_entry.notes)
                mood_entry.sentiment_score = sentiment['score']
            
            mood_entry.save()
            
            # Update student's last mood check
            request.user.last_mood_check = timezone.now()
            request.user.save()
            
            messages.success(request, f'Your mood has been logged! {mood_entry.mood_emoji}')
            return redirect('mood_tracker')
    else:
        form = MoodEntryForm()
    
    return redirect('mood_tracker')


@login_required
def mood_history(request):
    """
    Display full mood history.
    """
    entries = MoodEntry.objects.filter(student=request.user)
    return render(request, 'mood/mood_history.html', {'entries': entries})
