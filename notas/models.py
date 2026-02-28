from django.db import models

class Notas(models.Model):
    nome_aluno = models.CharField(max_length=250)
    nota = models.DecimalField(max_digits=5,decimal_places=2)

    
    def __str__(self):
        return self.nome_aluno


# Create your models here.
