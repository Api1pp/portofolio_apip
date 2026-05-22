from django import forms
from .models import Message

class ContactForm(forms.ModelForm):
    class Meta:
        model   = Message
        fields  = ['name', 'email', 'subject', 'message']
        widgets = {
            'name':    forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Nama Kamu'
            }),
            'email':   forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'Email Kamu'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Subjek'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 5, 'placeholder': 'Pesan kamu...'
            }),
        }