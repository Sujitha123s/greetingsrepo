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
    
    # selfintro view
class selfintroView(View):
    def get(self,request,*args,**kwargs):

        context={


            "name":"sujitha",
            "title":"dancer",
            "email":"abcd@gmail.com"
        }
        return render(request,"selfintro.html",context)
    


# data templates to view 
 
class mobileView(View):
    def get(self,request,*args,**kwargs):
        #context={
           # "name":"galaxy flip",
            #"display":"amould",
            #"price":"24000",
            #"brand":"samsung"
        #}
       # return render(request,"mobile.html",context)
    #passing data using for loop

        data=[
        {"id":1,"name":"edge20","price":"25000"},
        {"id":2,"name":"edge30","price":"23000"},
        {"id":3,"name":"edge40","price":"21000"},
      
      
        ]
       
        return render(request,"mobiles.html",{"mobiles":data})
    


class receipelistView(View):
    def get(self,request,*args,**kwargs):
        data=[
            {"id":1,"name":"tea","ingredients":"water,tea dust,milk,  sugar"},
            {"id":2,"name":" apple juice","ingredients":"water,apple,  sugar"},
            {"id":3,"name":"badam milk","ingredients":"badam powder,milk,  sugar"},
            {"id":4,"name":"chappati","ingredients":"water,wheat flour,salt"},
            {"id":5,"name":"upma","ingredients":"water,salt,rava,vegetables"},
            {"id":6,"name":"porrotta","ingredients":"water,all purpose flour,milk,  sugar"},
        ]    
        
        return render(request,"receipe_list.html",{"receipies":data})

