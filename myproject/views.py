from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Category, Comment, User
from django.contrib import messages    
from django.contrib.auth.hashers import make_password
from .argon import hash_password 
import string


# Display all blog posts
def index(request):
    queryset = Post.objects.all()

    return render(request, 'index.html', context={
        'posts': queryset
    })


# Create a new category
def create(request):

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()

        if not name:
            return render(request, 'create.html', {
                'error': 'Category name is required.'
            })

        Category.objects.create(
            name=name,
            description=description
        )

        return redirect('index')

    return render(request, 'create.html')

def post(request):

    categories = Category.objects.all()

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        category_id = request.POST.get('category')
        content = request.POST.get('content', '').strip()

        if not title or not content or not category_id:
            return render(request, 'post.html', {
                'categories': categories,
                'error': 'All fields are required.'
            })

        if len(title) > 200:
            return render(request, 'post.html', {
                'categories': categories,
                'error': 'Title cannot exceed 200 characters.'
            })

        try:
            category = Category.objects.get(id=category_id)
        except (Category.DoesNotExist, ValueError, TypeError):
            return render(request, 'post.html', {
                'categories': categories,
                'error': 'Please select a valid category.'
            })

        new_post = Post(
            title=title,
            category=category,
            content=content
        )

        new_post.save()

        return redirect('index')

    return render(request, 'post.html', {
        'categories': categories
    })



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Post, Category


def update_post(request):
    post_id = request.GET.get('post_id')
    post = get_object_or_404(Post, id=post_id)

    categories = Category.objects.all()

    if request.method == "POST":

        title = request.POST.get('title', '').strip()
        category_id = request.POST.get('category')
        content = request.POST.get('content', '').strip()

        if not title or not category_id or not content:
            messages.error(request, 'All fields are required.')

            return render(request, 'update_post.html', {
                'post': post,
                'categories': categories
            })

        if len(title) > 200:
            messages.error(request, 'Title cannot exceed 200 characters.')

            return render(request, 'update_post.html', {
                'post': post,
                'categories': categories
            })

        try:
            category = Category.objects.get(pk=category_id)

        except (Category.DoesNotExist, ValueError, TypeError):
            messages.error(request, 'Invalid category selected.')

            return render(request, 'update_post.html', {
                'post': post,
                'categories': categories
            })

        post.title = title
        post.category = category
        post.content = content

        post.save()

        messages.success(request, 'Post updated successfully.')

        return redirect('index')

    return render(request, 'update_post.html', {
        'post': post,
        'categories': categories
    })

def delete_post(request):

    post_id = request.GET.get('post_id')

    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":

        post.delete()

        messages.success(
            request,
            "Blog post deleted successfully."
        )

        return redirect('index')

    return render(request, 'delete_post.html', {
        'post': post
    })

def check_password(password, hashed_password):
    if len(password) <= 8:
        print("password must be")


def register(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password', '')

        # Case 1: Minimum 8 characters
        if len(password) < 8:
            return render(request, 'register.html', {
                'error': 'Password must be at least 8 characters long'
            })

        # Case 2: At least one uppercase letter
        elif not any(char.isupper() for char in password):
            return render(request, 'register.html', {
                'error': 'Password must contain at least one uppercase letter'
            })

        # Case 3: At least one lowercase letter
        elif not any(char.islower() for char in password):
            return render(request, 'register.html', {
                'error': 'Password must contain at least one lowercase letter'
            })

        # Case 4: At least one digit
        elif not any(char.isdigit() for char in password):
            return render(request, 'register.html', {
                'error': 'Password must contain at least one digit'
            })

        # Case 5: At least one special character
        elif not any(char in string.punctuation for char in password):
            return render(request, 'register.html', {
                'error': 'Password must contain at least one special character'
            })

        else:
            User.objects.create(
                username=username,
                email=email,
                password=hash_password(password)
            )

            return redirect('index')

    return render(request, 'register.html')
from .argon import verify_password


def login(request):

    if request.method == "POST":

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = User.objects.filter(username=username).first()

        if user is not None:

            if verify_password(password, user.password):

                request.session.cycle_key()
                request.session['user_id'] = user.id

                return redirect('index')

        return render(request, 'login.html', {
            'error': 'Invalid username or password.'
        })

    return render(request, 'login.html')

def reset_password(request):
    #Enter logic here
    #get username from user
    if request.method == 'POST':
        user = User.objects.get(id=user_id)
    #Generate otp
    otp = random.randint()


    return render(request, otp_page_view, 'otp_verify.html')
