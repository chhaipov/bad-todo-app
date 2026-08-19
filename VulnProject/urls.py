
from django.contrib import admin
from django.urls import path
from VulnApp import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('todo-list/', views.todo_list, name="todo-list"),
    # path('todo-detail/', views.todo_detail, name="todo-detail")

    path('todo-detail/<int:todo_id>/', views.todo_detail, name="todo-detail")
]

