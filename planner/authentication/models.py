from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class RoleChoice(models.TextChoices):

    USER = 'User', 'User'

    ADMIN = 'Admin' , 'Admin'

    COORDINATOR = 'Project Coordinator' , 'Project Coordinator'

    DEVELOPER = 'Developer' , 'Developer'

class TechChoices(models.TextChoices):

        BACKEND = 'Backend Developer' , 'Backend Developer'

        FRONTEND = "Frontend Developer" , 'Frontend developer'

        FULLSTACK = 'Fullstack developer' , 'Fullstack Developer'

        UI_UX = 'UI/UX Designer' , 'UI/UX Designer'

        TESTER = 'Software Tester' , 'Software Tester'

class Profile(AbstractUser):

    role = models.CharField(
        max_length=20,
        choices=RoleChoice.choices,
        default=RoleChoice.USER,
    )

    tech = models.CharField(max_length=30,choices=TechChoices.choices,null=True,blank=True)


    class Meta :

        swappable = 'AUTH_USER_MODEL'
        verbose_name = 'profiles'
        verbose_name_plural = 'profiles'

    def __str__(self):
        return f'{self.first_name}-{self.tech}'

    
