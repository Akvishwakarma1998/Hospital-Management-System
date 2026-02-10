from django.shortcuts import render,redirect
from django.http  import HttpResponse
from .models import Doctor,Appoint
from .forms import Ambul
from .models import Ambulance



def Appo(request):
     if request.method=='POST':
        nm=request.POST.get('Name')
        mb=request.POST.get('Mobile')
        em=request.POST.get('Date')
        ag=request.POST.get('Age')
        dp=request.POST.get('Department')
        ml='1'
        ad=request.POST.get('Address')
        re= Appoint(Name=nm,Mobile=mb,Age=ag,Male=ml,Date=em,Department=dp,Address=ad)
        re.save()
       
   
     return render(request,'Hosp/appoi.html')

def about(request):
    return render(request,'Hosp/about.html')

def pay(request):
    context = {
        'amount': 500
    }
    return render(request,'pay.html',context)

def Home(request):
    return render(request,'Hosp/Home.html')

def Policy(request):
    return render(request,'Hosp/policy.html')


def contact(request):
    return render(request,'Hosp/contact.html')

def Ser(request):
    return render (request,'Services/service.html',)

def depar(request):
    return render(request,'Hosp/department.html')

def car(request):
    return render(request,'Department/cardio.html')

def Den(request):
    return render(request,'Department/dentist.html')

def Uro(request):
    return render(request,'Department/Urology.html')

def Gastro(request):
    return render(request,'Department/Gastrointrology.html')

def Neu(request):
    return render(request,'Department/NeuroSurgery.html')

def Neph(request):
    return render(request,'Department/Neprology.html')

def Anesth(request):
    return render(request,'Department/Aneasthesia.html')

def Onco(request):
    return render(request,'Department/Oncology.html')

def chest(request):
    return render(request,'Department/chest.html')

def General(request):
    return render(request,'Department/General.html')

def Neuromed(request):
    return render(request,'Department/Neuromedicin.html')

def Breast(request):
    return render(request,'Department/Breast.html')

def Labor(request):
    return render(request,'Department/Laboratory.html')

def Lepro(request):
    return render(request,'Department/Leproscopic.html')

def opth(request):
    return render(request,'Department/Opthalm.html')

def physio(request):
    return render(request,'Department/Physiotherapy.html')

def plastic(request):
    return render(request,'Department/Palstic.html')

def dash(request):
    return render(request,'Hosp/dash.html')



# SERVICE
def Ambu(request):
    if request.method == 'POST':
      fm=Ambul(request.POST)
      if fm.is_valid():
       nm=request.POST.get['Patient_Name']
       mb=request.POST.get['Mobile_No']
       em=request.POST.get['Address']
       am=request.POST.get['Ambulance']
      
       reg= Ambulance(Name=nm, Mobile=mb,Address=em, Ambulance=am)
       reg.save()
       fm=Ambul()
    else:
       fm=Ambul()
    return render(request,'Services/Ambu.html',{'Ambu':fm})
    
def Blood(request):
    return render(request,'Services/Blood.html')

def Blog(request):
    return render(request,'Services/blog.html')

def Insu(request):
    return render(request,'Services/Insur.html')

def Food(request):
    return render(request,'Services/food.html')

def Daycare(request):
    return render(request,'Services/Daycare.html')




