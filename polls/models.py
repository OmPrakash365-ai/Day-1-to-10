from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password, identify_hasher

# Create your models here.

class users(models.Model):
    firstname = models.CharField(max_length=30)
    lastname = models.CharField(max_length=30)
    email = models.EmailField()
    
    def __str__(self):
        return f"{self.firstname} {self.lastname} <{self.email}>"
    

class FormModel(models.Model):
    #fields of the model
    title = models.CharField(max_length= 200)
    description = models.TextField()
    last_modified = models.DateTimeField(auto_now_add = True)
    img = models.ImageField(upload_to = "images/")

    #renames the instances of the models
    #with their title name 

def __str__(self):
    return self.title

class LoginUser(models.Model):
    """Simple login user model stored separately from Django's built-in User model for demonstration purposes."""
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)  # In a real application, use Django's built-in User model and password hashing
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def set_password(self, raw_password: str) -> None:
        """Hash and set a raw password."""
        self.password = make_password(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password(raw_password, self.password)
    
    def save(self, *args, **kwargs):
        # Ensure the password is always hashed once
        try: 
            identify_hasher(self.password)
        except ValueError:
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username
    

class signupUser(models.Model):
    """User model populated via signup form."""

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def set_password(self, raw_password: str) -> None:
        """Hash and set a raw password."""
        self.password = make_password(raw_password)
    
    def check_password(self, raw_password: str) -> bool:
        return check_password(raw_password, self.password)
    
    def save(self, *args, **kwargs):
        # Ensure the password is always hashed once
        try: 
            identify_hasher(self.password)
        except ValueError:
            self.password = make_password(self.password)

        super().save(*args, **kwargs)
        # Keep LoginUser in sync so login view works without extra logic
        login_user, _ = LoginUser.objects.get_or_create(username=self.username)
        login_user.password = self.password # already hashed above
        login_user.is_active = self.is_active
        login_user.save()

    def __str__(self):
        return self.username
    