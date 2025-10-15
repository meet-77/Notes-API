from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout   # ✅ import login correctly
from django.contrib.auth.decorators import login_required
from Task.models import Note_details

def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('firstname')
        last_name = request.POST.get('second_name')  # or change HTML name to 'last_name'
        username = request.POST.get('username')
        password = request.POST.get('password')

        # ✅ check if username exists
        if User.objects.filter(username=username).exists():
            messages.info(request, 'Username is already taken.')
            return redirect('/register/')

        # ✅ create user
        User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            password=password
        )

        messages.success(request, 'Account created successfully.')
        return redirect('/login/')   # ✅ redirect to login page after success

    return render(request, 'Register.html')


def login_view(request):   # ✅ renamed to avoid conflict
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        # ✅ check correct condition
        if user is None:
            messages.error(request, "Invalid username or password.")
            return redirect('/login/')  # or redirect('login') if using URL name

        # ✅ log the user in
        login(request, user)
        return redirect('/')  # change to your home/dashboard URL

    return render(request, 'login.html')



def home(request):
    return render(request , 'Home.html')

def add_note(request):
    if request.method == "POST":
        data = request.POST
        Note_title = data.get('title')
        Note_description = data.get('Description')
        
        Note_details.objects.create(
            Note_title=Note_title,
            Note_description=Note_description,
        )
        return redirect('/notes/')
    all_note = Note_details.objects.all()
    return render(request , 'Add_note.html',{'Note_details':all_note})

def update_note(request, id):
    note = Note_details.objects.get(id=id)

    if request.method == "POST":
        data = request.POST
        note.Note_title = data.get('title')
        note.Note_description = data.get('description')
        note.save()
        return redirect('/notes/')

    context = {'note': note}
    return render(request, 'Note_update.html', context)

def delete_note(request , id):
    queryset = Note_details.objects.get(id=id)
    queryset.delete()
    return redirect('/notes/')
        
        

def note(request):
    Notes = Note_details.objects.all()
    return render(request , 'Notes.html',{'Note_details':Notes})