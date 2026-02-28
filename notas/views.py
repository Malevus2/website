from django.shortcuts import render, get_object_or_404, redirect


from notas.models import Notas

def index(request):
   return render(request, 'index.html')

def dashboard(request):
    if request.method == 'GET':    
        dados = Notas.objects.all()
        return render(request, 'dashboard.html', {'notas': dados})

def cadastroNotas(request):
 
  if request.method == 'GET':    
    return render(request, 'cadastroNotas.html')
  else:
    nome_aluno = request.POST.get('nome_aluno')
    nota = request.POST.get('nota')

    cadNota = Notas(
      nome_aluno = nome_aluno,
      nota = nota,  
    )
    cadNota.save()
   
    return render(request, 'cadastroNotas.html')

def deleteNotas(request, id):
    nota = Notas.objects.get(id=id)
    nota.delete()
    return redirect('dash')
 
def update(request, id):
    nota = Notas.objects.get(id=id)      
    return render(request, 'updateNotas.html', {'nota':  nota})

def updateNotas(request, id):
    nota = get_object_or_404(Notas, id=id)
    if request.method == 'POST':
        nota.nome_aluno = request.POST.get('nome_aluno')
        nota.nota = float(request.POST.get('nota'))
 
        nota.save()
        return redirect('dash')
    return redirect('dash')
    