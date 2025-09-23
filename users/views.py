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
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.db.models import Q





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
            return redirect("login")
        else:
            # 🔹 Debug: Print all form errors to the console
            print("Form is not valid!")
            for field, errors in form.errors.items():
                for error in errors:
                    print(f"{field}: {error}")
    else:
        form = CustomUserCreationForm()

    return render(request, "users/signup.html", {"form": form})

@login_required
def dashboard_view(request):
    total_people = Person.objects.filter(owner=request.user).count()
    return render(request, "users/dashboard.html", {"total_people": total_people})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")

# Person can view the List
class PeopleListView(LoginRequiredMixin, ListView):
    model = Person
    template_name = "users/person_list.html"
    context_object_name = "people"
    paginate_by = 20

    def get_queryset(self):
        # Only show the current user's people
        query = self.request.GET.get("q")       # search term
        sort = self.request.GET.get("sort")     # ✅ define sort here
        qs = Person.objects.filter(owner=self.request.user)

        # Search filter
        if query:
            qs = qs.filter(
                Q(first_name__icontains=query) |
                Q(last_name__icontains=query) |
                Q(email__icontains=query)
            )

        # Sorting filter
        if sort == "first_name":
            qs = qs.order_by("first_name")
        elif sort == "last_name":
            qs = qs.order_by("last_name")
        elif sort == "recent":
            qs = qs.order_by("-created_at")  # make sure Person has created_at
        else:
            qs = qs.order_by("first_name")  # default sort

        return qs
    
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
    
class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "users/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        #Total People for logged-in user
        context['total_people'] = Person.objects.filter(owner=self.request.user).count()

        # Last five people added
        context['recent_people'] = Person.objects.filter(owner=self.request.user).order_by('-id')[:5]

        # Monthly count of people added
        monthly_data = (
            Person.objects.filter(owner=user)
            .annotate(month=TruncMonth('created_at'))  # assuming you have created_at field
            .values('month')
            .annotate(count=Count('id'))
            .order_by('month')
        )

        # Prepare labels and data for Chart.js
        context['chart_labels'] = [data['month'].strftime('%b %Y') for data in monthly_data]
        context['chart_data'] = [data['count'] for data in monthly_data]

        return context