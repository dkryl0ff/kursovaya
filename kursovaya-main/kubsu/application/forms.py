from django import forms

from .models import Statement


class StatementForm(forms.ModelForm):
    class Meta:
        model = Statement
        fields = [
            'work_type',
            'other_work_type',
            'direction',
            'fullname',
            'form_of_education',
            'supervisor_degree',
            'supervisor_position',
            'supervisor_fullname',
            'topic',
            'approved',
            'statement',
            'group',
        ]
        widgets = {
            'work_type': forms.RadioSelect(),
            'approved': forms.RadioSelect(),
            'statement': forms.RadioSelect(),
            'other_work_type': forms.TextInput(attrs={'placeholder': 'Например: научно-исследовательская работа'}),
            'supervisor_degree': forms.TextInput(attrs={'placeholder': 'Например: канд. физ.-мат. наук'}),
            'supervisor_position': forms.TextInput(attrs={'placeholder': 'Например: доцент'}),
            'supervisor_fullname': forms.TextInput(attrs={'placeholder': 'Фамилия Имя Отчество'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        work_type = cleaned_data.get('work_type')
        other_work_type = cleaned_data.get('other_work_type')

        if work_type == 'other' and not other_work_type:
            self.add_error('other_work_type', 'Укажите ваш тип работы.')

        if work_type != 'other':
            cleaned_data['other_work_type'] = ''

        return cleaned_data


class StatementEditForm(forms.ModelForm):
    class Meta:
        model = Statement
        fields = [
            'direction',
            'supervisor_degree',
            'supervisor_position',
            'supervisor_fullname',
            'topic',
            'work_type',
            'other_work_type',
            'approved',
            'statement',
            'group',
            'form_of_education',
        ]
        widgets = {
            'work_type': forms.Select(attrs={'class': 'edit-select'}),
            'approved': forms.Select(attrs={'class': 'edit-select'}),
            'statement': forms.Select(attrs={'class': 'edit-select'}),
            'direction': forms.Select(attrs={'class': 'edit-select'}),
            'form_of_education': forms.Select(attrs={'class': 'edit-select'}),
            'supervisor_degree': forms.TextInput(attrs={'class': 'edit-input'}),
            'supervisor_position': forms.TextInput(attrs={'class': 'edit-input'}),
            'supervisor_fullname': forms.TextInput(attrs={'class': 'edit-input'}),
            'topic': forms.TextInput(attrs={'class': 'edit-input'}),
            'other_work_type': forms.TextInput(attrs={'class': 'edit-input'}),
            'group': forms.TextInput(attrs={'class': 'edit-input'}),
        }
