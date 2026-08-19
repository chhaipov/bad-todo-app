from django.shortcuts import render
from .models import Todo

def todo_list(request):
    todos = Todo.objects.filter(user=request.user)

    context = {}
    context["todos"] = todos

    return render(request, "todo.html", context)

def todo_detail(request):
    id = request.GET.get("id")
    todo = Todo.objects.get(id=id)

    context = {}
    context["todo"] = todo

    return render(request, "todo_detail.html", context) 