from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from .models import Project,Task,Records

# Create your views here.

#Project List View 
class ProjectlistView(ListView):
    model=Project
    template_name="project_list.html"
    context_object_name="taskproject"

#Project Add list
class ProjectCreateView(CreateView):
    model=Project
    fields="__all__"
    template_name="project_form.html"
    success_url=reverse_lazy("project_list")

#Project update list
class ProjectUpdateView(UpdateView):
    model=Project
    fields="__all__"
    template_name="project_form.html"
    success_url=reverse_lazy("project_list")

#Project delete list
class ProjectDeleteView(DeleteView):
    model=Project
    success_url=reverse_lazy("project_list")   

#Task List View
class TasklistView(ListView):
    model=Task
    template_name="task_list.html"
    context_object_name="listtask"

#Task Add View
class TaskCreateView(CreateView):
    model=Task
    fields="__all__"
    template_name="task_form.html"
    success_url=reverse_lazy("task_list")

#Task Update View
class TaskUpdateView(UpdateView):
    model=Task
    fields="__all__"
    template_name="task_form.html"
    success_url=reverse_lazy("task_list")

#Task Delete View
class TaskDeleteView(DeleteView):
    model=Task
    success_url=reverse_lazy("task_list")

#Records List View
class RecordslistView(ListView):
    model=Records
    template_name="records_list.html"
    context_object_name="allrecords"

#Records Add View
class RecordsCreateView(CreateView):
    model=Records
    fields="__all__"
    template_name="records_form.html"
    success_url=reverse_lazy("records_list")