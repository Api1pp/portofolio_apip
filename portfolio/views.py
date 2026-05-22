from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Profile, AboutMe, Skill, Experience, Project, Contact
from .forms import ContactForm

def home(request):
    profile     = Profile.objects.first()
    skills      = Skill.objects.all().order_by('category')
    experiences = Experience.objects.all()
    projects    = Project.objects.filter(is_featured=True)
    education   = AboutMe.objects.all()
    contact     = Contact.objects.first()
    form        = ContactForm()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Simpan ke database
            msg_obj = form.save()

            # Kirim email notifikasi
            try:
                send_mail(
                    subject  = f"[Portfolio] {form.cleaned_data['subject']}",
                    message  = f"""
Kamu mendapat pesan baru dari portfolio website!

Dari    : {form.cleaned_data['name']}
Email   : {form.cleaned_data['email']}
Subjek  : {form.cleaned_data['subject']}

Pesan   :
{form.cleaned_data['message']}
                    """.strip(),
                    from_email    = settings.DEFAULT_FROM_EMAIL,
                    recipient_list= [settings.CONTACT_EMAIL],
                    fail_silently = False,
                )
                messages.success(request,
                    f"Terima kasih {form.cleaned_data['name']}! Pesanmu sudah terkirim ✉️")
            except Exception as e:
                messages.warning(request,
                    "Pesan tersimpan, tapi gagal mengirim email. Coba lagi nanti.")

            return redirect('home')

    context = {
        'profile':     profile,
        'skills':      skills,
        'experiences': experiences,
        'projects':    projects,
        'education':   education,
        'contact':     contact,
        'form':        form,
    }
    return render(request, 'portfolio/home.html', context)

# Create your views here.
