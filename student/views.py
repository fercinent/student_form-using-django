from django.shortcuts import render,redirect
from .models import Student

# READ
def home(request):
    students = Student.objects.all()
    return render(request,'home.html',{'students':students})

# CREATE
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']

        Student.objects.create(name=name,age=age,course=course)
        return redirect('/')

    return render(request,'add.html')

# UPDATE
def update_student(request,id):
    student = Student.objects.get(id=id)

    if request.method=="POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.save()
        return redirect('/')

    return render(request,'update.html',{'student':student})

# DELETE
def delete_student(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')
# ADMIN LOGIN
def admin_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        if username == "admin" and password == "admin123":
            return redirect('/admin_dashboard')

    return render(request,'admin_login.html')
def admin_dashboard(request):

    students = Student.objects.all()

    return render(request,'admin_dashboard.html',{'students':students})