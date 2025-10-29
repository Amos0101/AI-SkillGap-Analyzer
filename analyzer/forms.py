from django import forms
from .models import SkillEntry

class SkillEntryForm(forms.ModelForm):
    class Meta:
        model = SkillEntry
        fields = ['skill_category', 'experience_level', 'additional_info', 'resume']
        widgets = {
            'skill_category': forms.Select(attrs={'class': 'form-select'}),
            'experience_level': forms.Select(attrs={'class': 'form-select'}),
            'additional_info': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe your skills, tools, or projects...'
            }),
            'resume': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
