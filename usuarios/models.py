from django.db import models


# Create your models here.
class Usuario(models.Model):
    nome = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=50)
    pontos = models.IntegerField(default=0)

    def add_pontos(self):
        self.pontos += 10

    def __str__(self):
        return self.nome
