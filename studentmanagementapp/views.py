from django.shortcuts import render, redirect

from studentmanagementapp.forms import AddStudent
from studentmanagementapp.models import Student


# Create your views here.
def home_page(request):
    return render(request,'index.html')

def student_form(request):
    if request.method == 'POST':
        form = AddStudent(request.POST)
        if form.is_valid():
            age = form.cleaned_data['age']
            if age <= 17:
                form.add_error('age','Age must be greater than 17 ')
            else:
                form.save()
                return redirect('home_page')
    else:
        form = AddStudent()
    return render(request, 'student.html', {'form': form})

def student_view(request):
    data = Student.objects.all()
    return render(request, 'student_view.html', {'data': data})

def student_update(request,id):
    data = Student.objects.get(id=id)
    if request.method == 'POST':
        up_form = AddStudent(request.POST, request.FILES, instance=data)
        if up_form.is_valid():
            up_form.save()
            return redirect('student_view')
    else:
        up_form = AddStudent(instance=data)
    return render(request, 'student_update.html', {'up_form': up_form})

def student_delete(request,id):
    data = Student.objects.get(id=id)
    if request.method == 'POST':
        data.delete()
        return redirect('student_view')
    return render(request, 'student_delete.html', {'data': data})

def student_detail(request,id):
    data = Student.objects.get(id=id)
    return render(request, 'student_detail.html', {'data': data})