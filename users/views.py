from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm, PersonForm
from django.shortcuts import HttpResponse
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .models import CustomUser, Person
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView



# Create your views here.

def home(request):
    return render(request, "home.html")

def login_view(request):   # renamed to avoid conflict
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password.")

    else:
        form = AuthenticationForm()

    return render(request, "users/login.html", {"form": form})

def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! You can log in.")
            return redirect("login") #redirect to login page
    else:
        form = CustomUserCreationForm()

    return render(request, "users/signup.html", {"form": form})

@login_required
def dashboard_view(request):
    return render(request, "users/dashboard.html")

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")

# Person can view the List
class PeopleListView(LoginRequiredMixin, ListView):
    model =  Person
    template_name = "users/person_list.html"
    context_object_name = "people"
    paginate_by = 20

    def get_queryset(self):
        # only show the current user's person's
        return Person.objects.filter(owner=self.request.user)

# Person can see the details
class PersonDetailView(LoginRequiredMixin, DetailView):
    model = Person
    template_name = "users/person_detail.html"
    context_object_name = "person"

    def get_queryset(self):
        return Person.objects.filter(owner=self.request.user)
    
# Person can create view
class PersonCreateView(LoginRequiredMixin, CreateView):
    model = Person
    form_class = PersonForm
    template_name = "users/person_form.html"
    success_url = reverse_lazy("person_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        messages.success(self.request, "Person Created Successfully.")
        return super().form_valid(form)
    
# Person can update view
class PersonUpdateView(LoginRequiredMixin, UpdateView):
    model = Person
    form_class = PersonForm
    template_name = "users/person_form.html"
    success_url = reverse_lazy("person_list")

    def get_queryset(self):
        return Person.objects.filter(owner=self.request.user)
    
    def test_func(self):
        obj = self.get_object()
        return obj.owner == self.request.user
    
    def form_valid(self, form):
        messages.success(self.request, "Person updated successfully.")
        return super().form_valid(form)
    
# Person can delete view
class PersonDeleteView(LoginRequiredMixin, DeleteView):
    model = Person
    template_name = "users/person_confirm_delete.html"
    success_url = reverse_lazy("person_list")

    def get_queryset(self):
        return Person.objects.filter(owner=self.request.user)
    
    def test_func(self):
        obj = self.get_object()
        return obj.owner == self.request.user
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Person deleted")
        return super().delete(request, *args, **kwargs)