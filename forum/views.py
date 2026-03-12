from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
import random
from .models import Post, Like, Comment
from .forms import ForumPostForm


def generate_anonymous_name():
    adjectives = ['Gentle', 'Brave', 'Calm', 'Kind', 'Wise', 'Hopeful', 'Peaceful', 'Strong']
    nouns = ['Soul', 'Heart', 'Mind', 'Spirit', 'Star', 'Moon', 'Cloud', 'Wave']
    return f"{random.choice(adjectives)} {random.choice(nouns)}"


def forum_index(request):
    category = request.GET.get('category')
    search = request.GET.get('search')
    
    posts = Post.objects.filter(is_approved=True).prefetch_related('likes', 'comments')
    
    if category:
        posts = posts.filter(category=category)
    
    if search:
        posts = posts.filter(
            Q(title__icontains=search) | Q(content__icontains=search)
        )
    
    posts = posts[:50]
    categories = Post.CATEGORY_CHOICES
    
    return render(request, 'forum/forum.html', {
        'posts': posts,
        'categories': categories,
        'selected_category': category,
        'search_query': search,
    })


@login_required
def create_post(request):
    if request.method == 'POST':
        form = ForumPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.anonymous_name = generate_anonymous_name()
            post.save()
            messages.success(request, 'Your post has been shared anonymously!')
            return redirect('forum')
    else:
        form = ForumPostForm()
    
    return render(request, 'forum/create_post.html', {'form': form})


def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id, is_approved=True)
    comments = post.comments.all()
    
    user_liked = False
    if request.user.is_authenticated:
        user_liked = post.likes.filter(user=request.user).exists()
    
    return render(request, 'forum/post_detail.html', {
        'post': post,
        'comments': comments,
        'user_liked': user_liked,
    })


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == "POST":
        content = request.POST.get("content")
        
        Comment.objects.create(
            user=request.user,
            post=post,
            content=content
        )
    
    return redirect(request.META.get("HTTP_REFERER", "forum"))


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    like, created = Like.objects.get_or_create(
        user=request.user,
        post=post
    )
    
    if not created:
        like.delete()
    
    return redirect(request.META.get("HTTP_REFERER", "forum"))


@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'forum/my_posts.html', {'posts': posts})
