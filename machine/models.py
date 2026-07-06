from django.db import models

# Create your models here.
class Machine(models.Model):
    CRITICALITY = [
        ('BAIXA', 'Baixa'),
        ('MEDIA', 'Média'),
        ('ALTA', 'Alta'),
        ('URGENTE', 'Urgente'),
    ]
    
    STATUS = [
        ('AGUARDANDO', 'Agurdando análise'),
        ('EM_ANALISE', 'Em análise'),
        ('EM_MANUTENCAO', 'Em manutenção'),
        ('FINALIZADO', 'Manutenção finalizada'),
    ]
    
    partNumber = models.CharField(
        max_length=50,
        unique=True,
        #primary_key=True #Cria a chave primaria
    ) #código unico
    name = models.TextField(max_length=255, default='no name')
    description = models.TextField(max_length=255, default='no descrip')
    createAt = models.DateTimeField(auto_now_add=True)
    modelPart = models.TextField(max_length=255, default='not info')
    serialNumber = models.CharField(max_length=255, default='not info')
    
    
    
    def __str__(self):
        return self.partNumber