from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views import generic
from .models import Course, Lesson, Enrollment, Question, Choice, Submission


# Define the index view
class CourseListView(generic.ListView):
    template_name = 'onlinecourse/course_list.html'
    context_object_name = 'course_list'

    def get_queryset(self):
        return Course.objects.all()


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(request, 'onlinecourse/course_details_bootstrap.html', {'course': course})


def enroll(request, course_id):
    if request.method == 'POST':
        course = get_object_or_404(Course, pk=course_id)
        # Create an enrollment record for the current user and the course
        # Normally you'd check if user is authenticated
        # enrollment = Enrollment(user=request.user, course=course, mode='honor')
        # enrollment.save()
        return redirect(reverse('onlinecourse:course_details', args=(course.id,)))


# <HINT> Function to handle submit button
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == 'POST':
        # <HINT> Get the enrollment of the current user for checking his/her results later
        # In a real app, use request.user. For this lab, we might assume a single user or get one
        # enrollment = Enrollment.objects.get(user=request.user, course=course)
        # Assuming we have an enrollment (or creating one for the lab)
        enrollment = Enrollment.objects.filter(course=course).first()
        if not enrollment:
            # Handle case where user is not enrolled if necessary
            return redirect(reverse('onlinecourse:course_details', args=(course.id,)))

        # <HINT> Create a submission object
        submission = Submission(enrollment=enrollment)
        submission.save()

        # <HINT> Get the selected choice ids from the form
        selected_choice_ids = []
        for key, value in request.POST.items():
            if key.startswith('choice_'):
                selected_choice_ids.append(int(value))

        # <HINT> Add the selected choices to the submission object
        for choice_id in selected_choice_ids:
            choice = Choice.objects.get(pk=choice_id)
            submission.choices.add(choice)
        
        submission.save()
        return redirect(reverse('onlinecourse:show_exam_result', args=(course.id, submission.id)))


# <HINT> Function to show the exam result
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    
    # <HINT> Calculate the total score
    total_score = 0
    questions = Question.objects.filter(lesson__course=course)
    
    results = []
    for question in questions:
        selected_choices = submission.choices.filter(question=question)
        is_correct = question.is_get_score(selected_choices.values_list('id', flat=True))
        if is_correct:
            total_score += question.grade
        
        results.append({
            'question': question,
            'is_correct': is_correct,
            'selected_choices': selected_choices
        })
    
    # <HINT> Pass the score, submission, and course detail to the result template
    context = {
        'course': course,
        'submission': submission,
        'total_score': total_score,
        'results': results,
        'passed': total_score >= 10 # Example threshold
    }
    
    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
