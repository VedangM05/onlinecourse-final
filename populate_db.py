import os
import django
from django.utils import timezone
from django.contrib.auth import get_user_model

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finalproject.settings')
django.setup()

from onlinecourse.models import Course, Lesson, Instructor, Learner, Question, Choice, Enrollment

# 1. Create a superuser
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'adminpassword')
    print("Superuser 'admin' created.")

# 2. Link some users to Learners and Instructors
admin = User.objects.get(username='admin')
if not Instructor.objects.filter(user=admin).exists():
    inst = Instructor.objects.create(user=admin, full_name="John Doe", total_learners=100)
    print("Instructor 'John Doe' created.")

# 3. Create a course
if not Course.objects.filter(name='Introduction to Python').exists():
    course = Course.objects.create(
        name='Introduction to Python',
        description='Learn the basics of Python programming.',
        pub_date=timezone.now().date(),
        total_enrollment=10
    )
    course.instructors.add(Instructor.objects.first())
    print("Course 'Introduction to Python' created.")

# 4. Create lessons
course = Course.objects.get(name='Introduction to Python')
if not Lesson.objects.filter(course=course).exists():
    l1 = Lesson.objects.create(title='Python Basics', order=1, course=course, content='Welcome to Python.')
    l2 = Lesson.objects.create(title='Data Structures', order=2, course=course, content='Lists, Tuples, Dictionaries.')
    print("Lessons created.")

# 5. Create questions and choices
l1 = Lesson.objects.get(title='Python Basics')
if not Question.objects.filter(lesson=l1).exists():
    q1 = Question.objects.create(lesson=l1, course=course, question_text='What is Python?', grade=5)
    Choice.objects.create(question=q1, choice_text='A snake', is_correct=False)
    Choice.objects.create(question=q1, choice_text='A programming language', is_correct=True)
    
    q2 = Question.objects.create(lesson=l1, course=course, question_text='Is Python case sensitive?', grade=5)
    Choice.objects.create(question=q2, choice_text='Yes', is_correct=True)
    Choice.objects.create(question=q2, choice_text='No', is_correct=False)
    print("Questions and Choices created.")

# 6. Create an enrollment for the admin
if not Enrollment.objects.filter(user=admin, course=course).exists():
    Enrollment.objects.create(user=admin, course=course, date_enrolled=timezone.now().date(), mode='honor')
    print("Enrollment for admin created.")
