from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Question, Choice, Submission, Course

def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == 'POST':
        for question in course.question_set.all():
            selected_choice_id = request.POST.get(f"question_{question.id}")
            if selected_choice_id:
                selected_choice = get_object_or_404(Choice, pk=selected_choice_id)
                submission = Submission(
                    user=request.user,
                    question=question,
                    selected_choice=selected_choice
                )
                submission.save()
        return redirect('onlinecourse:show_exam_result', course_id=course.id)

def show_exam_result(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    submissions = Submission.objects.filter(user=request.user, question__course=course)
    
    total_questions = course.question_set.count()
    correct_answers = sum(1 for sub in submissions if sub.selected_choice.is_correct)
    
    context = {
        'course': course,
        'grade': (correct_answers / total_questions) * 100 if total_questions > 0 else 0,
        'correct_answers': correct_answers,
        'total_questions': total_questions
    }
    return render(request, 'onlinecourse/exam_result.html', context)
