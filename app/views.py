from django.shortcuts import render,redirect
from app.forms import StudentForm
from app.models import Student

# Create your views here.
def home(request):
    template_name="home.html"
    return render(request,template_name)

def register(request):
    form=StudentForm()
    if request.method=="POST":
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("data")
    template_name="register.html"
    context={'form':form}
    return render(request,template_name,context)

def data(request):
    student=Student.objects.all()
    template_name="data.html"
    context={'student':student}
    return render(request,template_name,context)