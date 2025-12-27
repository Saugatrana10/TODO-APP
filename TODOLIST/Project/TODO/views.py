from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import Tasks
# Create your views here.

def home(request):
 return render(request, 'home.html')

def task(request):
    if request.method == "POST":
        task_name = request.POST.get("task")
        time = request.POST.get("time")
        status = request.POST.get("status")
        completed = True if status == "completed" else False
        t=Tasks(title=task_name, time=time, completed=completed)
        t.save()
        messages.success(request, "Task submitted successfully")
        return redirect('list')

    return render(request, 'Task.html')

def Task_list(request):
     tasks=Tasks.objects.all().order_by('id')
     return render (request, 'List.html',{'tasks':tasks})

def delete (request,id):
       data= get_object_or_404(Tasks, id=id)
       data.delete()
       messages.success(request, "The Task is deleted successfully")
       return redirect('list')