from django.contrib import messages
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import SkillEntryForm
from .models import SkillEntry
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def dashboard(request):
    user = request.user
    return render(request, 'dashboard.html', {'user': user})

def landing(request):
    return render(request, 'landing.html')

def analyze_skills(request):
    if request.method == 'POST':
        form = SkillEntryForm(request.POST, request.FILES)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, "Your skills have been submitted for analysis.")
            # Redirect straight to the results page
            return redirect('analysis_results')
    else:
        form = SkillEntryForm()

    # We won’t display entries here anymore — they’ll go to the dashboard
    return render(request, 'analyze_skills.html', {'form': form})

def analysis_results(request):
    # Dummy data – this will later be replaced with actual AI output from the Jupyter notebook
    dummy_results = {
        'skill_score': 75,
        'missing_skills': ['Machine Learning', 'Docker', 'Kubernetes'],
        'recommended_courses': [
            'Introduction to Machine Learning (Coursera)',
            'Docker for Beginners (Udemy)',
            'Kubernetes Fundamentals (Google Cloud)'
        ]
    }

    return render(request, 'analysis_results.html', {'results': dummy_results})
