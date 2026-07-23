from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Person
# from django.shortcuts import redirect


# Create your views here.
def index(request):
    # return HttpResponse("<h1>Wayu ME/<h1>") เป็นข้อความธรรมดา
    name = 'Admin wayu ME'
    age = 25
    # return render(request, "index.html", {"fname":name, "age":age})  ###ดึง Template มาจาก .html
    all_Person = Person.objects.all()
    # all_Person = Person.objects.filter(age=35)  ##กรองข้อมูลตามเงื่อนไข
    return render(request, "index.html", {"all_Person": all_Person})

def about(request):
    # return HttpResponse("<h1>เกี่ยวกับเรา/<h1>")
    return render(request, "about.html")

def form(request):
    # return HttpResponse("แบบฟอร์ม")
    #check if the request method is POST
    if request.method == "POST":
        #get the data from the form
        name = request.POST.get("name")
        age = request.POST.get("age")

        #create a new Person object and save it to the database
        person = Person.objects.create(
            name=name, 
            age=age
        )
        person.save()  ##บันทึกข้อมูลลงฐานข้อมูล
        print(name, age)

        ###เปลี่ยนเส้นทาง
        return redirect("/")  # หรือใช้ path ที่คุณต้องการ
    else :
        print("This is not a POST request")

        return render(request, "form.html")