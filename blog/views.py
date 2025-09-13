from django.shortcuts import render
from django.http import HttpResponse

posts=[
    {
        'author':'Salai David Poi Hlan',
        'title':'BLog Post1',
        'content':'First post content',
        'date_posted':'13 September 2025'
    },
       {
        'author':'Jane Doe',
        'title':'BLog Post2',
        'content':'Second post content',
        'date_posted':'14 September 2025'
    }
]


def home(request):
    context={
        'posts':posts
    }
    return render(request,'blog/home.html',context)


def about(request):
    return render(request,'blog/aboout.html',{'title':'About'})