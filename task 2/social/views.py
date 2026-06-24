from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Post, Comment, Like, Follow, Profile
from .forms import UserRegisterForm, PostForm, UserUpdateForm, ProfileUpdateForm


# ──────────────────────────────────────────────
# Authentication Views
# ──────────────────────────────────────────────

def register(request):
    if request.user.is_authenticated:
        return redirect('feed')
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('feed')
    else:
        form = UserRegisterForm()
    return render(request, 'social/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('feed')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in successfully!')
            return redirect('feed')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'social/login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('login')


# ──────────────────────────────────────────────
# Profile Views
# ──────────────────────────────────────────────

@login_required
def profile(request):
    user = request.user
    posts = user.posts.all()
    followers_count = user.followers_set.count()
    following_count = user.following_set.count()
    context = {
        'profile_user': user,
        'posts': posts,
        'followers_count': followers_count,
        'following_count': following_count,
    }
    return render(request, 'social/profile.html', context)


@login_required
def edit_profile(request):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)
    return render(request, 'social/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
        'profile_user': request.user,
    })


@login_required
def user_profile(request, username):
    user = get_object_or_404(User, username=username)
    posts = user.posts.all()
    followers_count = user.followers_set.count()
    following_count = user.following_set.count()
    is_following = Follow.objects.filter(follower=request.user, following=user).exists()
    context = {
        'profile_user': user,
        'posts': posts,
        'followers_count': followers_count,
        'following_count': following_count,
        'is_following': is_following,
    }
    return render(request, 'social/user_profile.html', context)


# ──────────────────────────────────────────────
# Feed View
# ──────────────────────────────────────────────

@login_required
def feed(request):
    following_users = Follow.objects.filter(follower=request.user).values_list('following', flat=True)
    posts = Post.objects.filter(author__in=list(following_users) + [request.user.id]).select_related('author')
    return render(request, 'social/feed.html', {'posts': posts})


# ──────────────────────────────────────────────
# Post Views
# ──────────────────────────────────────────────

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('feed')
    else:
        form = PostForm()
    return render(request, 'social/create_post.html', {'form': form})


@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.select_related('author')
    if request.method == 'POST' and request.POST.get('content'):
        Comment.objects.create(
            post=post,
            author=request.user,
            content=request.POST['content']
        )
        messages.success(request, 'Comment added!')
        return redirect('post_detail', pk=post.pk)
    return render(request, 'social/post_detail.html', {
        'post': post,
        'comments': comments,
    })


@login_required
def edit_post(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'social/edit_post.html', {'form': form, 'post': post})


@login_required
@require_POST
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    post.delete()
    messages.success(request, 'Post deleted successfully!')
    return redirect('feed')


# ──────────────────────────────────────────────
# Like Views
# ──────────────────────────────────────────────

@login_required
@require_POST
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    Like.objects.get_or_create(post=post, user=request.user)
    return JsonResponse({'liked': True, 'count': post.likes_count()})


@login_required
@require_POST
def unlike_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    Like.objects.filter(post=post, user=request.user).delete()
    return JsonResponse({'liked': False, 'count': post.likes_count()})


# ──────────────────────────────────────────────
# Follow Views
# ──────────────────────────────────────────────

@login_required
@require_POST
def follow_user(request, username):
    user = get_object_or_404(User, username=username)
    if user != request.user:
        Follow.objects.get_or_create(follower=request.user, following=user)
    return JsonResponse({'following': True, 'count': user.followers_set.count()})


@login_required
@require_POST
def unfollow_user(request, username):
    user = get_object_or_404(User, username=username)
    Follow.objects.filter(follower=request.user, following=user).delete()
    return JsonResponse({'following': False, 'count': user.followers_set.count()})
from django.shortcuts import render

# Create your views here.
