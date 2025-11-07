from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from .models import Job
from .forms import JobForm, MessageForm, ProfileForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpResponseForbidden
from .forms import UserEditForm, ApplicationForm
from django.db.models import Q
from django.core.paginator import Paginator

# View function to list all job posts
from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Job, Application, Category, Message

def job_list(request):
    query = request.GET.get('q')
    location = request.GET.get('location')
    company = request.GET.get('company')
    category_id = request.GET.get('category')

    job_queryset = Job.objects.all().order_by('-date_posted')

    if query:
        job_queryset = job_queryset.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(location__icontains=query)
        )

    if location:
        job_queryset = job_queryset.filter(location__icontains=location)

    if company:
        job_queryset = job_queryset.filter(company__icontains=company)
    
    if category_id:
        job_queryset = job_queryset.filter(category_id=category_id)

    # ✅ PAGINATION HERE
    paginator = Paginator(job_queryset, 5)  # 5 jobs per page
    page_number = request.GET.get('page')
    jobs = paginator.get_page(page_number)  # ✅ THIS is the fix

    # Distinct values for dropdown filters
    locations = Job.objects.values_list('location', flat=True).distinct()
    companies = Job.objects.values_list('company', flat=True).distinct()
    categories = Category.objects.all()

    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,  # ✅ this must be the Page object
        'query': query,
        'location': location,
        'company': company,
        'category_id': category_id,
        'locations': locations,
        'companies': companies,
        'categories': categories,
    })


@login_required
def job_create(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            print("POSTED CATEGORY VALUE:", request.POST.get('category'))
            job = form.save(commit=False)  # Create instance but don't save yet
            job.posted_by = request.user   # Assign logged-in user
            job.save()                     # Save instance to get a pk
            print("✅ job.pk =", job.pk)
            return redirect('job_detail', pk=job.pk)  # Redirect using the pk
        else:
            print("❌ form errors:", form.errors)
    else:
        form = JobForm()
    return render(request, 'jobs/job_form.html', {'form': form})

def job_detail(request, pk):
    # Fetch the job with the given primary key or show 404 if not found
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log in user automatically after registration
            return redirect('job_list')
    else:
        form = UserCreationForm()

    return render(request, 'jobs/register.html', {'form': form})

def custom_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('/')  # change 'home' to your landing page
    return redirect('/')

@login_required
def dashboard_view(request):
    return render(request, 'jobs/dashboard.html')

@login_required
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.posted_by != request.user:
        return HttpResponseForbidden("You are not allowed to edit this job.")
    
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm(instance=job)
    return render(request, 'jobs/job_form.html', {'form': form})

@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.posted_by != request.user:
        return HttpResponseForbidden("You are not allowed to delete this job.")
    
    if request.method == 'POST':
        job.delete()
        return redirect('job_list')
    return render(request, 'jobs/job_confirm_delete.html', {'job': job})

@login_required
def dashboard(request):
    jobs = Job.objects.filter(posted_by=request.user).order_by('-date_posted')
    return render(request, 'jobs/dashboard.html', {'jobs': jobs})

@login_required
def dashboard_my_jobs(request):
    jobs = Job.objects.filter(posted_by=request.user).order_by('-date_posted')
    return render(request, 'jobs/my_jobs.html', {'jobs': jobs})

@login_required
def edit_profile(request):
    user_form = UserEditForm(instance=request.user)
    profile_form = ProfileForm(instance=request.user.profile)

    if request.method == 'POST':
        user_form = UserEditForm(request.POST, instance=request.user)
        profile_form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('dashboard')

    return render(request, 'jobs/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })


@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            return redirect('job_detail', pk=job.pk)
    else:
        form = ApplicationForm()
    return render(request, 'jobs/apply_job.html', {'form': form, 'job': job})

@login_required
def job_applications(request, pk):
    job = get_object_or_404(Job, pk=pk)

    # Only allow job owner to see applications
    if job.posted_by != request.user:
        return HttpResponseForbidden("You are not allowed to view these applications.")

    applications = job.applications.all().order_by('-date_applied')
    return render(request, 'jobs/job_applications.html', {'job': job, 'applications': applications})

@login_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user).select_related('job').order_by('-date_applied')
    return render(request, 'jobs/my_applications.html', {'applications': applications})

@login_required
def send_message(request, job_id, recipient_id):
    job = get_object_or_404(Job, pk=job_id)
    recipient = get_object_or_404(User, pk=recipient_id)

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.recipient = recipient
            msg.job = job
            msg.save()
            return redirect('job_detail', pk=job.pk)
    else:
        form = MessageForm()

    return render(request, 'jobs/send_message.html', {
        'form': form,
        'job': job,
        'recipient': recipient,
    })

@login_required
def inbox(request):
    messages = request.user.received_messages.select_related('sender', 'job').order_by('-timestamp')
    return render(request, 'jobs/inbox.html', {'messages': messages})

@login_required
def conversation_thread(request, job_id, user_id):
    job = get_object_or_404(Job, pk=job_id)
    other_user = get_object_or_404(User, pk=user_id)

    # Only show messages between current user and other user, about this job
    messages = Message.objects.filter(
        job=job,
        sender__in=[request.user, other_user],
        recipient__in=[request.user, other_user]
    ).order_by('timestamp')

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.recipient = other_user
            msg.job = job
            msg.save()
            return redirect('conversation_thread', job_id=job.pk, user_id=other_user.pk)
    else:
        form = MessageForm()

    return render(request, 'jobs/conversation_thread.html', {
        'job': job,
        'other_user': other_user,
        'messages': messages,
        'form': form
    })

