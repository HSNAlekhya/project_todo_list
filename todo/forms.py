from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = "__all__"
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Hide the date field and make it non-required
        self.fields['date'].widget = forms.HiddenInput()
        self.fields['date'].required = False