from django.shortcuts import render
from django.views.generic import View
# Create your views here.
 # views are simply a python clss
 # each view must a subclass of django.views.generics.view

# url:localhost:8000/helloworld
# method get



class HelloWorldView(View):

    def get (self,request,*args,**kwargs):
        return render(request,"Hello_World.html")


class GoodMorningView(View):
    def get(self,request,*args,**kwargs):
        return render(request,"morning.html")
    

class sujithaView(View):
    def get(self,request,*args,**kwargs):
        return render(request,"sujitha.html")


