from django.shortcuts import render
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
    
    login_user = request.user 

    todo = Todo.objects.get(id=todo_id)
    if login_user != todo.user:
        return HttpResponse("You dont have permission to access this record.")

    context = {}
    context["todo"] = todo

    return render(request, "todo_detail.html", context) 

#insecure direct object reference (IDOR) 