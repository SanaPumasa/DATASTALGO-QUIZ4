from django.shortcuts import render

def HomeView(request):
    return render(request, 'Screens/HomeScreen.jsx')