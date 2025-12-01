from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentFrom

# Create your views here.

def index(request):
    posts = Student.objects.all()
    print(posts)
    context = {
        "posts":posts
    }
    return render(request, 'index.html', context)


def create_student(request):
    if request.method == "POST":
        form = StudentFrom(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentFrom()
    return render(request, 'create_student.html', {'form':form})

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    print(id)
    form = StudentFrom(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request, 'update_student.html', {'form':form})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        return redirect('index')
    return render(request, 'delete_student.html', {'student':student})

