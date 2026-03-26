from django.contrib import admin
# <HINT> Import any new Models here
from .models import Course, Lesson, Instructor, Learner, Question, Choice


# <HINT> Register QuestionInline and ChoiceInline here
class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 5


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 5


class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ('question_text', 'lesson', 'grade')
    list_filter = ['lesson']


class LessonAdmin(admin.ModelAdmin):
    list_display = ['title']


class CourseAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]
    list_display = ('name', 'pub_date')
    list_filter = ['pub_date']
    search_fields = ['name', 'description']


class InstructorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'total_learners']


# <HINT> Register Question and Choice models here
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Instructor, InstructorAdmin)
admin.site.register(Learner)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
