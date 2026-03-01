from multiprocessing import context
from urllib import request
from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView # TemplateView is a class-based view that renders a template. It is a built-in view that is provided by Django. It is a subclass of View class.
# Create your views here.

# Create your views here.
def home(request):
    context	=	{		#	new
    "inventory_list":	["Widget	1",	"Widget	2",	"Widget	3"],
    "greeting":	"THAnk	you	FOR	visitING.",
    }
    return	render(request,	"home.html",context)	

class about(TemplateView): # This class extends TemplateView class.
    template_name = "about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs) #It calls the parent class’s version of get_context_data(), so that it can get the default context data that the TemplateView provides. Then, it adds a new key-value pair to the context dictionary, where the key is "greeting" and the value is "Welcome to the about page!". Finally, it returns the updated context dictionary.
        context['greeting'] = "Welcome to the about page!"  
        context["contact_address"] = "123 Main Street"
        context["phone_number"] = "555-555-5555"
        return context

# here we override the get_context_data() method of the TemplateView class to add additional context data that we want to pass to the template. 

# 🧠 Full Flow

# User → /about/
# ↓
# AboutPageView runs
# ↓
# get_context_data() adds address + phone
# ↓
# Django renders about.html
# ↓
# Template accesses variables