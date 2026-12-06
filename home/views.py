from django.shortcuts import render
from django.http import HttpResponse, Http404
from django.views.decorators.http import require_GET
from django.http import JsonResponse

menu = """
<nav>
    <a href="/">Principal</a> |
    <a href="/sobre/">Sobre</a> |
    <a href="/contato/">Contato</a> |
    <a href="/ajuda/">Ajuda</a> |
    <a href="/exibir_item/1/">Exibir Item</a> |
    <a href="/perfil/1/">Perfil</a> |
    <a href="/dia_semana/1/">Dia da Semana</a>
</nav>
"""

def index(request):
    return HttpResponse(menu + "<h1>Página Principal</h1>")

def sobre(request):
    return HttpResponse(menu + "<h1>Sobre</h1><p>Informações sobre o nosso sistema.</p>")

def contato(request):
    return HttpResponse(menu + "<h1>Contato</h1><p>Esta é a página de contato.</p>")

def ajuda(request):
    return HttpResponse(menu + "<h1>Ajuda</h1><p>Esta é a página de ajuda.</p>")

def exibir_item(request, id):
    return render(request, "exibir_item.html", {'id': id})

def perfil(request, usuario):
    return render(request, "perfil.html", {'usuario': usuario})
    
def dia_semana(request, numero):
    # Dicionário mapeando o número para o dia da semana
    dias = {
        1: "Domingo",
        2: "Segunda-feira",
        3: "Terça-feira",
        4: "Quarta-feira",
        5: "Quinta-feira",
        6: "Sexta-feira",
        7: "Sábado"
    }
    resultado = dias.get(numero, "Dia inválido")
    return HttpResponse(menu + f"<h1>Dia da Semana</h1><p>O dia passado {numero} corresponde a: {resultado}</p>")
    
        6: "Sábado",
        7: 
        
    }
    resultado = dias.get(numero, "Dia inválido")
    return HttpResponse(menu + f"<h1>Dia da Semana</h1><p>O dia passado {numero} corresponde a: {resultado}</p>")
    
    