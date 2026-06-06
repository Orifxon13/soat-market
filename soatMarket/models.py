from django.db import models
from django.contrib.auth.models import User


# 📂 CATEGORY
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# ⌚ WATCH
class Watch(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    name = models.CharField(max_length=200)

    brand = models.CharField(max_length=100)

    price = models.IntegerField()

    description = models.TextField()

    image = models.ImageField(upload_to='watches/')

    def __str__(self):
        return self.name


# ❤️ LIKE MODEL
class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    watch = models.ForeignKey(Watch, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'watch')

    def __str__(self):
        return f"{self.user.username} - {self.watch.name}"


class Comment(models.Model):
    watch = models.ForeignKey(Watch, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name