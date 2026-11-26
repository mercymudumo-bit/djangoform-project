from django.shortcuts import get_object_or_404, redirect, render
from .models import Post
from .forms import createPostForm   

# Create your views here.
def post_list(request):
    posts = Post.objects.all().order_by('-date')
    return render(request, 'posts/posts_list.html', {'posts': posts})


def post_page(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'posts/post_page.html', {'post': post})

def post_new(request):
    if request.method == 'POST':
        form = createPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            if request.user.is_authenticated:
                post.author = request.user
            post.save()
            return redirect('posts:list')
    else:
        form = createPostForm()
    return render(request, 'posts/post_new.html', {'form': form})