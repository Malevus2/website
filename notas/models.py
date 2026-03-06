from django.db import models

class Notas(models.Model):
    nome_aluno = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20) # Aceita (71) 99999-9999
    
    def _str_(self):
        return self.nome_aluno


# Create your models here.
