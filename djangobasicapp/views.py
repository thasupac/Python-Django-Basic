from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
    # return HttpResponse("<h1>Wayu ME/<h1>") เป็นข้อความธรรมดา
    name = 'Admin wayu ME'
    age = 25
    return render(request, "index.html", {"fname":name, "age":age})  ###ดึง Template มาจาก .html

def about(request):
    # return HttpResponse("<h1>เกี่ยวกับเรา/<h1>")
    return render(request, "about.html")

def form(request):
    # return HttpResponse("แบบฟอร์ม")
    return render(request, "form.html")