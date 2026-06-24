// SocialConnect - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // CSRF token helper
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    const csrftoken = getCookie('csrftoken');

    // Like button functionality
    document.querySelectorAll('.like-btn').forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const postId = this.dataset.postId;
            const isLiked = this.dataset.liked === 'true';
            const url = isLiked ? '/post/' + postId + '/unlike/' : '/post/' + postId + '/like/';

            fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrftoken,
                    'Content-Type': 'application/json',
                },
            })
            .then(response => response.json())
            .then(data => {
                const countSpan = this.querySelector('.like-count');
                if (countSpan) countSpan.textContent = data.count;
                this.dataset.liked = data.liked.toString();
                if (data.liked) {
                    this.classList.add('active');
                } else {
                    this.classList.remove('active');
                }
            })
            .catch(err => console.error('Like error:', err));
        });
    });

    // Follow button functionality
    document.querySelectorAll('.follow-btn').forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const username = this.dataset.username;
            const isFollowing = this.dataset.following === 'true';
            const url = isFollowing ? '/unfollow/' + username + '/' : '/follow/' + username + '/';

            fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrftoken,
                    'Content-Type': 'application/json',
                },
            })
            .then(response => response.json())
            .then(data => {
                this.dataset.following = data.following.toString();
                if (data.following) {
                    this.classList.remove('btn-primary');
                    this.classList.add('btn-danger');
                    this.innerHTML = '<i class="fas fa-user-minus"></i> Unfollow';
                } else {
                    this.classList.remove('btn-danger');
                    this.classList.add('btn-primary');
                    this.innerHTML = '<i class="fas fa-user-plus"></i> Follow';
                }
            })
            .catch(err => console.error('Follow error:', err));
        });
    });
});
