from django.urls import path
from . import views

app_name = 'onlinecourse'

urlpatterns = [
    # route is a string contains a URL pattern
    # view refers to the view function
    # name the URL
    path('', views.CourseListView.as_view(), name='index'),
    path('course/<int:course_id>/', views.course_details, name='course_details'),
    path('course/<int:course_id>/enroll/', views.enroll, name='enroll'),
    # <HINT> Add path for submit
    path('course/<int:course_id>/submit/', views.submit, name='submit'),
    # <HINT> Add path for show_exam_result
    path('course/<int:course_id>/submission/<int:submission_id>/result/', views.show_exam_result, name='show_exam_result'),
]
