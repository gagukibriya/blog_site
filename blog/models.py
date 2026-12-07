from django.db import models
from shared.models import TimeStampMixin
from django.contrib.auth.models import User

# Create your models here.

class Category(TimeStampMixin):
    category_name =models.CharField(max_length=255)

    def __str__(self):
        return self.category_name



class Post(TimeStampMixin):
    STATUS_CHOICE = [
        ('draft','DRAFT'),
        ('published','PUBLISHED'),
    ]
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.ForeignKey(
        to= Category,
        on_delete= models.CASCADE,
        related_name='posts',
        null=True,
        blank=True
    )
    status = models.CharField(max_length=15,choices=STATUS_CHOICE,default='draft')
    author = models.ForeignKey(
        to=User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='post'
    )

    def __str__(self):
        return f"{self.category}-{self.title}"


class Comment(TimeStampMixin):
    post = models.ForeignKey(
        to=Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    author = models.ForeignKey(
        to=User,
        on_delete=models.CASCADE,
        null = True,
        blank= True,
        related_name='comments'
    )

    body = models.TextField()

    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies'
    )

    def __str__(self):
        return f"Reply- {self.body[:10]}" if self.parent else f"parent- {self.body[:10]}"



