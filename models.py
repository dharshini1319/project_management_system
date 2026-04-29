from django.db import models

# Create your models here.

class Project(models.Model):
    DEPARTMENT_CHOICES = [
        ('hr','HR'),('accounts','ACCOUNTS'),
        ('training','Training'),('development','Development')
    ]

    user_name=models.CharField(max_length=100)
    project=models.CharField(max_length=100)
    department=models.CharField(max_length=50,choices=DEPARTMENT_CHOICES)
    client=models.CharField(max_length=100)
    time_log=models.DateField()
    project_update=models.CharField(max_length=100)
    notification_alart_time=models.DateField()
    command=models.CharField(max_length=100)

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent')
    ]

    STATUS_CHOICES = [
        ('to_do', 'To Do'),
        ('in_process', 'In Process'),
        ('completed', 'Completed'),
        ('review', 'Review'),
        ('on_hold', 'On Hold')
    ]

    user_name = models.CharField(max_length=20)
    task_title = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    assigned_to = models.CharField(max_length=100)
    priority = models.CharField(max_length=100, choices=PRIORITY_CHOICES)
    status = models.CharField(max_length=100, choices=STATUS_CHOICES)
    due_date = models.DateField()
    start_date = models.DateField()

    def __str__(self):
        return self.task_title


class Records(models.Model):
    ACTION_CHOICES = [
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('completed', 'Completed')
    ]

    ITEM_CHOICES = [
        ('project', 'Project'),
        ('task', 'Task'),
        ('user', 'User'),
        ('file', 'File')
    ]

    action_type = models.CharField(max_length=100, choices=ACTION_CHOICES)
    item_type = models.CharField(max_length=100, choices=ITEM_CHOICES)
    description_of_action = models.CharField(max_length=100)
    performed_by = models.CharField(max_length=100)
    timestamp = models.DateField()

    def __str__(self):
        return self.description_of_action
