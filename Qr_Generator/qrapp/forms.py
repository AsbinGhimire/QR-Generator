from django import forms

class QRCodeForm(forms.Form):
    text = forms.CharField(
        label="Text / URL",
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter text or URL'
        })
    )
