from django.contrib import admin
from .models import Question, Choice, Submission, Lesson, Course, Instructor, Learner

# 1. Implementation of ChoiceInline
class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 5

# 2. Implementation of QuestionInline
class QuestionInline(admin.StackedInline):
    model = Question
    extra = 5

# 3. Implementation of QuestionAdmin
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['question_text', 'pub_date']
    list_filter = ['pub_date']
    search_fields = ['question_text']

# 4. Implementation of LessonAdmin
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title']
    inlines = [QuestionInline]

# Registering models
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Course)
admin.site.register(Instructor)
admin.site.register(Learner)
