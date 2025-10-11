from django.db import models

# Create your models here

class Region(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='refions/')

    def __str__(self):
        return self.name

class Trek(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', 'easy'),  
        ('Moderate', 'moderate'), 
        ('Hard', 'hard'), 
    ]
    title = models.CharField(max_length=255)
    # slug = models.SlugField(unique=True)
    overview = models.TextField()
    difficulty = models.CharField(max_length=20, choices = DIFFICULTY_CHOICES)
    duration = models.PositiveIntegerField(help_text="Duration in Days")   #in days
    price = models.DecimalField(max_digits=10, decimal_places=2)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='treks')
    itinerary = models.TextField()
    image = models.ImageField(upload_to='treks/')
    # created_at = models.DateTimeField(auto_now_add=True)
    # updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.region.name}"

class TrekImage(models.Model):
    trek = models.ForeignKey(Trek, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='trek_gallery/')
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.trek.title} - {self.caption}"