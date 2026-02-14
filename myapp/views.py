from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .models import Course, Enrollment, Profile
from .forms import UserRegisterForm, ProfileForm

def home(request):
    return render(request, 'home.html')

def signup(request):
    form = UserRegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        Profile.objects.create(user=user)
        login(request, user)
        return redirect('/')
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('/')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('/login/')

@login_required
def profile(request):
    form = ProfileForm(request.POST or None, request.FILES or None,
                       instance=request.user.profile)
    if form.is_valid():
        form.save()
    return render(request, 'profile.html', {'form': form})

def courses(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})

@login_required
def course_detail(request, id):
    course = Course.objects.get(id=id)
    if request.method == "POST":
        Enrollment.objects.create(student=request.user, course=course)
        return redirect('/enrollments/')
    return render(request, 'course_detail.html', {'course': course})

@login_required
def enrollments(request):
    data = Enrollment.objects.filter(student=request.user)
    return render(request, 'enrollments.html', {'data': data})

@login_required
def payment(request):
    return render(request, 'payment.html')