from django.shortcuts import render, get_object_or_404, redirect


from notas.models import Notas

def index(request):
   return render(request, 'index.html')

def dashboard(request):
    if request.method == 'GET':    
        dados = Notas.objects.all()
        return render(request, 'dashboard.html', {'notas': dados})

def cadastroNotas(request):
    if request.method == "POST":
        # Estas variáveis SÓ existem dentro do IF POST
        nome = request.POST.get('nome_aluno')
        tel = request.POST.get('telefone')
        
        # O comando de criar no banco DEVE estar dentro do IF
        Notas.objects.create(nome_aluno=nome, telefone=tel)
        return redirect('/dashboard/')
    
    # Se não for POST (ou seja, for GET), ele apenas mostra a página
    return render(request, 'cadastroNotas.html')

def deleteNotas(request, id):
    nota = get_object_or_404(Notas, id=id) # Se não existir, ele dá erro 404 em vez de travar o site
    nota.delete()
    return redirect('/dashboard/')
 
def updateNotas(request, id):
    nota = Notas.objects.get(id=id)
    
    if request.method == "POST":
        novo_nome = request.POST.get('nome_aluno')
        novo_tel = request.POST.get('telefone')
        
        # Atualiza e Salva
        nota.nome_aluno = novo_nome
        nota.telefone = novo_tel
        nota.save()
        
        # 1º Retorno: Após salvar, vai para o dashboard
        return redirect('/dashboard/')

    # 2º Retorno (O que estava faltando!): 
    # Se NÃO for POST, ele precisa carregar a página de edição.
    # Essa linha deve estar alinhada com o primeiro 'if'
    return render(request, 'updateNotas.html', {'nota': nota})
    
