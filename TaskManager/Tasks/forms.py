
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Task, Priority, Status


class CustomUser(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            'title','description', 'category', 'priority', 'status', 'progress', 'due_date' ]
        widgets = {
            'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 3}),
            'progress': forms.NumberInput(attrs={'min': 0, 'max': 100})
        }
 # Optional: custom dropdown labels
        priority = forms.ModelChoiceField(
            queryset=Priority.objects.all(),
            empty_label="Select Priority",
            required=False,
            widget=forms.Select(attrs={'class': 'priority-dropdown'})
        )

        status = forms.ModelChoiceField(
            queryset=Status.objects.all(),
            empty_label="Select Status",
            required=False,
            widget=forms.Select(attrs={'class': 'status-dropdown'})
        )