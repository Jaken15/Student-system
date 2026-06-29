from django.shortcuts import render,redirect,get_object_or_404
from .models import Students,Subjects,Enrollment,Question,Choice
from django.http import HttpResponse,Http404,HttpResponseRedirect
from django.db.models import F

# Create your views here.

def Create(request):
    if request.method == "POST":

        new_student = request.POST.get("username")
        new_subject = request.POST.get("subject")
        new_grade = request.POST.get("grade")

        try:
            student_object, _  = Students.objects.get_or_create(name=new_student)
            subject_object, _ = Subjects.objects.get_or_create(name=new_subject)

            Enrollment.objects.create(
                student=student_object,
                subject=subject_object,
                grade=new_grade
            )

        except Students.DoesNotExist:
            return HttpResponse("Student does not exist")
        return HttpResponse("Successs")
    return redirect("home")

def Home(request):
    student_object = Students.objects.all()
    enrollement = Enrollment.objects.all()

    return render(request,'Home.html',{
        "students":student_object,
        "subjects":enrollement
    })

def detail(request,question_id):
    question = get_object_or_404(Question,pk=question_id)
    return render(request,"Choice.html",
                  {
                      "question":question
                  })

def results(request,question_id):
    question = get_object_or_404(Question,id=question_id)
    return render(request,"result.html",
                  {
                      "question":question
                  })

def vote(request,question_id):
    question = get_object_or_404(Question,pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["chocie"])
    except (KeyError,Choice.DoesNotExist):
        return render(request,"Choice.html",
                      {
                          "question":question,
                          "error_message":"You dint Select a choice",
                      })
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        return HttpResponseRedirect(reversed("Choice.html",args=(question.id)))   

