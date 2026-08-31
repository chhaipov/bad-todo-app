from django.shortcuts import render, redirect
from .models import Todo
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

def todo_list(request):
    todos = Todo.objects.filter(user=request.user)

    context = {}
    context["todos"] = todos

    return render(request, "todo.html", context)

@login_required(login_url="/admin/")
def todo_detail(request, todo_id):
    # id = request.GET.get("id")
    if request.method == "GET":    
        login_user = request.user 

        todo = Todo.objects.get(id=todo_id)
        if login_user != todo.user:
            return HttpResponse("You dont have permission to access this record.")

        context = {}
        context["todo"] = todo

        return render(request, "todo_detail.html", context) 

    if request.method == "POST":
        id = request.POST.get("id")
        description = request.POST.get("description")
        title = request.POST.get("title")

        todo = Todo.objects.get(id=id)
        todo.title = title
        todo.description = description
        todo.save()

        return redirect("todo-detail", todo_id=todo.id)

