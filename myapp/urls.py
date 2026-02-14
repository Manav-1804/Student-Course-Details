from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('profile/', views.profile, name='profile'),

    path('courses/', views.courses, name='course_list'),
    path('course/<int:id>/', views.course_detail, name='course_detail'),

    path('enrollments/', views.enrollments, name='enrollments'),

    path('payment/', views.payment, name='payment'),

]