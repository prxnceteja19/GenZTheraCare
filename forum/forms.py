from django import forms
from .models import Post, Comment


class ForumPostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'content', 'category')
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'What\'s on your mind?', 'class': 'form-control'}),
            'content': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Share your thoughts...', 'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
        }


class ForumCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('content',)
        widgets = {
            'content': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Write a supportive comment...', 'class': 'form-control'}),
        }
