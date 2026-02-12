from django.db import models


class Users(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    password = models.CharField(max_length=225)
    image = models.ImageField(upload_to="user/", default="user.png")
    role = models.CharField(max_length=50, default="User")

    class Meta:
        db_table = "users"

    def __str__(self):
        return self.name
