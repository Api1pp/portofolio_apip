from django.db import models


class Profile(models.Model):
    name        = models.CharField(max_length=100)
    title       = models.CharField(max_length=150)
    bio         = models.TextField(
                    help_text="Teks SINGKAT untuk Hero section (1–2 kalimat)"
                  )
    about_text  = models.TextField(
                    blank=True,
                    help_text="Deskripsi PANJANG untuk About Me section. "
                              "Pisahkan paragraf dengan baris kosong."
                  )
    photo       = models.ImageField(
                    upload_to='profile/', blank=True, null=True,
                    help_text="Foto profile (fallback jika static file tidak ada)"
                  )
    location    = models.CharField(max_length=100, blank=True)
    resume      = models.FileField(upload_to='resume/', blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Profile"


class AboutMe(models.Model):
    DEGREE_CHOICES = [
        ('SD',  'SD'),
        ('SMP', 'SMP'),
        ('SMA', 'SMA/SMK'),
        ('D3',  'D3'),
        ('S1',  'S1'),
        ('S2',  'S2'),
        ('S3',  'S3'),
    ]
    degree      = models.CharField(max_length=10, choices=DEGREE_CHOICES)
    institution = models.CharField(max_length=200)
    major       = models.CharField(max_length=200, blank=True)
    start_year  = models.IntegerField()
    end_year    = models.IntegerField(null=True, blank=True)
    description = models.TextField(blank=True)
    gpa         = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.degree} - {self.institution}"

    class Meta:
        ordering = ['-end_year', '-start_year']
        verbose_name_plural = "About Me (Education)"


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('language',  'Programming Language'),
        ('framework', 'Framework / Library'),
        ('database',  'Database'),
        ('tools',     'Tools & DevOps'),
        ('soft',      'Soft Skills'),
        ('other',     'Other'),
    ]
    name        = models.CharField(max_length=100)
    category    = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.IntegerField(default=80)
    icon        = models.CharField(max_length=100, blank=True,
                    help_text="Font Awesome class, e.g. 'fab fa-python'")

    def __str__(self):
        return f"{self.name} ({self.category})"

    class Meta:
        ordering = ['category', '-proficiency']


class Experience(models.Model):
    TYPE_CHOICES = [
        ('experience', 'Work / Internship Experience'),
        ('position',   'Organization / Position'),
    ]
    type        = models.CharField(max_length=20, choices=TYPE_CHOICES, default='experience')
    company     = models.CharField(max_length=200)
    role        = models.CharField(max_length=200)
    start_date  = models.DateField()
    end_date    = models.DateField(null=True, blank=True)
    description = models.TextField()
    is_current  = models.BooleanField(default=False)
    image       = models.ImageField(
                    upload_to='experience/', blank=True, null=True,
                    help_text="Foto dokumentasi kegiatan (opsional)"
                  )

    def __str__(self):
        return f"{self.role} @ {self.company}"

    class Meta:
        ordering = ['-start_date']


class Project(models.Model):
    title       = models.CharField(max_length=200)
    description = models.TextField()
    tech_stack  = models.CharField(max_length=300,
                    help_text="Contoh: Python, Django, PostgreSQL")
    image       = models.ImageField(upload_to='projects/', blank=True, null=True)
    github_url  = models.URLField(blank=True)
    live_url    = models.URLField(blank=True)
    date        = models.DateField()
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-date']


class Contact(models.Model):
    instagram = models.URLField(blank=True)
    linkedin  = models.URLField(blank=True)
    email     = models.EmailField()
    github    = models.URLField(blank=True)

    def __str__(self):
        return f"Contact — {self.email}"

    class Meta:
        verbose_name_plural = "Contact Info"


class Message(models.Model):
    name    = models.CharField(max_length=100)
    email   = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"From {self.name} — {self.subject}"

    class Meta:
        ordering = ['-sent_at']