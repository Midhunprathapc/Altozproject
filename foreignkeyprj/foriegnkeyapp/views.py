from pyexpat.errors import messages

from django.shortcuts import render, redirect
from .models import Course, Student

def home(request):
    return render(request, 'home.html')

def add_course(request):
    return render(request, 'add_course.html')

def add_coursedb(request):
    if request.method == 'POST':
        c_name = request.POST.get('course')
        c_fee = request.POST.get('fee')
        course = Course(course_name=c_name, fee=c_fee)
        course.save()
        return redirect('add_course')

def add_student(request):
    courses = Course.objects.all()
    return render(request, 'add_student.html', {'course': courses})

def add_studentdb(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        age = request.POST.get('age')
        j_date = request.POST.get('date')
        sel_course = request.POST.get('sel_course')
        
        
        course_obj = Course.objects.get(id=sel_course)
        
        student = Student(
            student_name=name, 
            student_address=address, 
            student_age=age, 
            joining_date=j_date, 
            course=course_obj
        )
        student.save()
        return redirect('add_student')

def show_details(request):
    students = Student.objects.all()
    return render(request, 'show_details.html', {'students': students})


def edit(request, pk):
    student = Student.objects.get(id=pk)
    courses = Course.objects.all()
    
    if request.method == 'POST':
        student.student_name = request.POST.get('name')
        student.student_address = request.POST.get('address')
        student.student_age = request.POST.get('age')
        student.joining_date = request.POST.get('date')      
        course_id = request.POST.get('sel_course')
        student.course = Course.objects.get(id=course_id)
        student.save()
        return redirect('show_details')
        
    return render(request, 'edit.html', {'student': student, 'course': courses})

def delete(request, pk):
    student = Student.objects.get(id=pk)
    student.delete()
    return redirect('show_details')


def adminhome(request):
    return render(request, 'adminhome.html')


def login1(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user=auth.authenticate(username=username,password=password)
        
        if user is not None:
            if user.is_staff == 1:
                login(request, user)
                return redirect('adminhome')
            else:
                auth.login(request, user)
                messages.info(request,f'welcome {username}')
                return redirect('about')
        else:
            messages.info(request,'invalid username or password')
            return redirect('loginpage')
    return render(request, 'login.html')