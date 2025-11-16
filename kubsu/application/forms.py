# application/forms.py
from django import forms
from .models import Statement

class StatementForm(forms.ModelForm):
    class Meta:
        model = Statement
        fields = '__all__'
        widgets = {
            'work_type': forms.RadioSelect(),
            'approved': forms.RadioSelect(),
            'statement': forms.RadioSelect(),
        }

class StatementEditForm(forms.ModelForm):
    class Meta:
        model = Statement
        fields = ['direction', 'head', 'topic', 'work_type', 'approved', 'statement', 'group', 'form_of_education']
        widgets = {
            'work_type': forms.Select(attrs={'class': 'edit-select'}),
            'approved': forms.Select(attrs={'class': 'edit-select'}),
            'statement': forms.Select(attrs={'class': 'edit-select'}),
            'direction': forms.Select(attrs={'class': 'edit-select'}),
            'form_of_education': forms.Select(attrs={'class': 'edit-select'}),
            'head': forms.TextInput(attrs={'class': 'edit-input'}),
            'topic': forms.TextInput(attrs={'class': 'edit-input'}),
            'group': forms.TextInput(attrs={'class': 'edit-input'}),
        }