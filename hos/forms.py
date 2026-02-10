
from django import forms
from .models import Appoint

# class Appoi(forms.ModelForm):
#     class Meta:
#       model = Appoint
#       fields = '__all__'

class Ambul(forms.Form):
    CHOICES = [
       ('paid',"Paid"),
     ('free','Free')]
    
    Patient_Name = forms.CharField(label='Patient Name',widget=forms.TextInput(attrs={'class':'form-control'}))
    Mobile_No = forms.IntegerField(label='Mobile No',widget=forms.TextInput(attrs={'class':'form-control'}))
    Address = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    Ambulance = forms.ChoiceField(choices= CHOICES,widget=forms.Select(attrs={'class':'form-control'}))
    