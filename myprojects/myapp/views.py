from django.shortcuts import render
from django.http import HttpResponse
#from .models import Employee
#from .models import Detail
##from .models import Student_ser
#from rest_framework import viewsets
#from .serializer import StudentSerializer
from .models import Student_Signals

 
# Create your views here.

def home(request):
    return HttpResponse('Welcome to Django....')

#Employee.objects.create(name = "Arul",age = 23)

#Detail.objects.create(name = "Aakash",age = 18) 


#ORM
#Queryset:

'''data = Employee.objects.all() #Queryset
print("Data:",data)
for i in data:
    print(i.name)'''

#Insert:
#Employee.objects.create(name = "nazar ali",age = 34)


#select*from Employee where age=23;
#data = Employee.objects.get(age=23)
#print(data)

#update:
'''data = Employee.objects.get(id=1)
data.age= 34
data.save()'''

#delete :
'''data = Employee.objects.all()   #delete from Employee where id = 1 ;
data.delete()'''


'''class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student_ser.objects.all()    #for read all the data(display)
    serializer_class = StudentSerializer'''

#signals value inserted:
Student_Signals.objects.create(name = "Arul",age = 24)
