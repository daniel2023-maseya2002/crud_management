from django.shortcuts import render
from django.shortcuts import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse(
        '''<div>
            <h1>Welcome To our User Management Home</h1>
            <p>This site is for user management you can manage your user</p>
            <a href="#">
                <button>Get Start</button>
            </a>
        </div>'''
    )
