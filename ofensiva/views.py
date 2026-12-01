from django.shortcuts import render
from datetime import timedelta
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render
from django.utils import timezone

from uniquiz.models import PartidaCompetitiva, SessaoIndividual

def calcular_dias_seguidos(usuario):
    datas_individuais = SessaoIndividual.objects.filter(
        usuario=usuario,
        status__in=['em_andamento', 'finalizada'],
    ).values_list('data_inicio', flat=True)

    datas_competitivas = PartidaCompetitiva.objects.filter(
        Q(jogador1=usuario) | Q(jogador2=usuario),
        status__in=['em_andamento', 'finalizada'],
    ).values_list('data_criacao', flat=True)

    dias_estudo = {
        timezone.localtime(dt).date()
        for dt in list(datas_individuais) + list(datas_competitivas)
        if dt is not None
    }

    hoje = timezone.localdate()
    ontem = hoje - timedelta(days=1)

    if hoje in dias_estudo:
        cursor = hoje
    elif ontem in dias_estudo:
        cursor = ontem
    else:
        return 0, sorted(dias_estudo, reverse=True)

    sequencia = 0
    while cursor in dias_estudo:
        sequencia += 1
        cursor -= timedelta(days=1)

    return sequencia, sorted(dias_estudo, reverse=True)


@login_required(login_url='uniquiz:login')
def minha_ofensiva(request):
    dias_seguidos, dias_estudo = calcular_dias_seguidos(request.user)
    hoje = timezone.localdate()

    ultimos_7_dias = []
    nomes_semana = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']
    dias_set = set(dias_estudo)

    for i in range(6, -1, -1):
        dia = hoje - timedelta(days=i)
        ultimos_7_dias.append({
            'data': dia,
            'dia_semana': nomes_semana[dia.weekday()],
            'estudou': dia in dias_set,
            'eh_hoje': dia == hoje,
        })

    context = {
        'dias_seguidos': dias_seguidos,
        'estudou_hoje': hoje in dias_set,
        'total_dias_ativos': len(dias_estudo),
        'ultimos_7_dias': ultimos_7_dias,
    }
    return render(request, 'ofensiva/minha-ofensiva.html', context)
