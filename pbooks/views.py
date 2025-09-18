from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import librarybooks,collection

# Create your views here.
def display(request):
    return HttpResponse(' welcome to the VCUBE LIBRARY')


    
def login(request):
    if request.method=="GET":
        return render(request,'action/login.html')
    if request.method=='POST':
        obj=librarybooks.objects.all()
        return render(request,'action/main.html',{'data':obj})


def main(request):
    if request.method=="GET":
        # return render(request,'action/main.html')
        obj=librarybooks.objects.all()
        return render(request,'action/main.html',{'data':obj})
    if request.method=="POST":
       sno = request.POST.get("lno")
    #    print("Received lno:", sno)
       #return HttpResponse(f"Book with lno {lno} added to collection.")
       booksdata=librarybooks.objects.get(lno=sno)
       collection.objects.create(title=booksdata.title,author=booksdata.author)
       obj=collection.objects.all()
       return render(request,'action/collections.html',{'data':obj})

    
def insert(request):
    if request.method=='GET':
        return render (request,'action/insert.html')
    if request.method=='POST':
        sno=request.POST['sno']
        booktitle=request.POST['booktitle']
        author=request.POST['author']
        year=request.POST['year']
        librarybooks.objects.create(lno=sno,title=booktitle,author=author,year=year)
        return redirect('mainurl')
        # return redirect('inserturl')
    
def delete(request):

    obj=librarybooks.objects.all().delete()
    
    return HttpResponse('deleted')


def collections(request):
    if request.method=='GET':
       obj=collection.objects.all()
       return render(request,'action/collections.html',{'data':obj})
    if request.method=='POST':
        return redirect('mainurl')
    


def drop(request,bno):
    if request.method=="GET":
       eobj=collection.objects.get(id=bno)
       return render (request,'action/drop.html',{'num':eobj})
    if request.method=='POST':
        eobj=collection.objects.get(id=bno)
        eobj.delete()
        return redirect('collectionurl')
    