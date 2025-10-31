consumo = {}
historicos_consumos = {'Reagentes para bioquímica clínica(setembro)': 50, 'Reagentes hematológicos(setembro)': 75, 'Tubos de ensaio descartáveis(setembro)': 90,
                       'Reagentes para bioquímica clínica(agosto)': 60, 'Reagentes hematológicos(agosto)': 80, 'Tubos de ensaio descartáveis(agosto)': 100}
estoque_final_iterativo = {}
estoque_final_recursivo = {}
estoque = {'Reagentes para bioquímica clínica': 100, 'Reagentes hematológicos': 200, 'Tubos de ensaio descartáveis': 150}
limites_reposicao = {'Reagentes para bioquímica clínica': 20, 'Reagentes hematológicos': 30, 'Tubos de ensaio descartáveis': 75}

def _obter_limite_num(valor):
    """Converte valor de limite em número.

    - Se for lista de históricos, retorna int(media*1.1).
    - Se for int/float, retorna int(valor).
    - Caso contrário, retorna 0.
    """
    if isinstance(valor, list):
        if len(valor) == 0:
            return 0
        media = sum(valor) / len(valor)
        return int(media * 1.1)
    if isinstance(valor, (int, float)):
        return int(valor)
    return 0

def registrar_consumo(estoque, consumo):
    # inserir o consumo do estoque
    for item in estoque.keys():
        # input do usuario
        quantidade_consumida = int(input(f'Informe a quantidade consumida de {item}: '))
        while quantidade_consumida < 0 or quantidade_consumida > estoque[item]:
            print("Quantidade consumida não pode ser negativa ou maior que o estoque disponível. Tente novamente.")
            quantidade_consumida = int(input(f'Informe a quantidade consumida de {item}: '))
        consumo[item] = quantidade_consumida
    # Printando fora do dicionario
    print("\nConsumo registrado:")
    for item, quantidade in consumo.items():
        print(f"{item}: {quantidade}")
    return consumo

def atualizar_estoque_final_iterativo(consumo, estoque):
    for item, quantidade in estoque.items():
        if item in consumo:
            estoque_final_iterativo[item] = quantidade - consumo[item]
        else:
            estoque_final_iterativo[item] = quantidade
    # Printando fora do dicionario
    for item, quantidade in estoque_final_iterativo.items():
        print(f"{item}: {quantidade}")

    return estoque_final_iterativo

def atualizar_estoque_final_recursivo(consumo, estoque, estoque_final_recursivo=None):
    if estoque_final_recursivo is None:
        estoque_final_recursivo = {}

    if not estoque:
        # Printando fora do dicionario
        for item, quantidade in estoque_final_recursivo.items():
            print(f"{item}: {quantidade}")
        return estoque_final_recursivo

    # Seleciona um item sem mutar o dicionário original
    item, quantidade = next(iter(estoque.items()))
    restante = dict(estoque)
    restante.pop(item)

    if item in consumo:
        estoque_final_recursivo[item] = quantidade - consumo[item]
    else:
        estoque_final_recursivo[item] = quantidade

    # Chamada recursiva com os três argumentos obrigatórios
    return atualizar_estoque_final_recursivo(consumo, restante, estoque_final_recursivo)

def atualiza_limites_reposicao_iterativo(historicos_consumos):
    # Agrupar valores por item base (removendo o sufixo do mês)
    historico_por_item = {}
    for chave, valor in historicos_consumos.items():
        base = chave.split('(')[0].strip()
        historico_por_item.setdefault(base, []).append(valor)

    # Calcular média por item base e atualizar limite
    for base, valores in historico_por_item.items():
        if base in limites_reposicao and len(valores) > 0:
            media_consumo = sum(valores) / len(valores)
            limites_reposicao[base] = int(media_consumo * 1.1)  # Aumenta em 10%
    # Printando fora do dicionario
    for item, quantidade in limites_reposicao.items():
        print(f"{item}: {quantidade}")

    return limites_reposicao

def atualiza_limites_reposicao_recursivo(historicos_consumos, agregados=None):
    if agregados is None:
        agregados = {}

    if not historicos_consumos:
        limites_numericos = {}
        for base, valores in agregados.items():
            if valores:
                media = sum(valores) / len(valores)
                limites_numericos[base] = int(media * 1.1)
        # Printando fora do dicionario ao final da recursividade
        for item, quantidade in limites_numericos.items():
            print(f"{item}: {quantidade}")

        return limites_numericos

    # Seleciona um par chave/valor sem mutar o dicionário original
    chave, valor = next(iter(historicos_consumos.items()))
    restante = dict(historicos_consumos)
    restante.pop(chave)

    base = chave.split('(')[0].strip()
    agregados.setdefault(base, []).append(valor)

    # Chamada recursiva
    return atualiza_limites_reposicao_recursivo(restante, agregados)

def define_estado_reposicao_estoque_iterativo(estoque_final, limites_reposicao):
    estado_reposicao = {}
    for item, quantidade in estoque_final.items():
        limite = _obter_limite_num(limites_reposicao[item])
        if quantidade < limite:
            estado_reposicao[item] = 'REPOR'
        else:
            estado_reposicao[item] = 'ESTOQUE OK'
    # Printando fora do dicionario
    for item, status in estado_reposicao.items():
        print(f"{item}: {status}")

    return estado_reposicao

def define_estado_reposicao_estoque_recursivo(estoque_final, limites_reposicao, estado_reposicao=None):
    if estado_reposicao is None:
        estado_reposicao = {}

    if not estoque_final:
        # Printando fora do dicionario
        for item, status in estado_reposicao.items():
            print(f"{item}: {status}")

        return estado_reposicao

    # Seleciona um item sem mutar o dicionário original
    item, quantidade = next(iter(estoque_final.items()))
    restante = dict(estoque_final)
    restante.pop(item)

    limite = _obter_limite_num(limites_reposicao[item])
    if quantidade < limite:
        estado_reposicao[item] = 'REPOR'
    else:
        estado_reposicao[item] = 'ESTOQUE OK'

    return define_estado_reposicao_estoque_recursivo(restante, limites_reposicao, estado_reposicao)

# ======================== Algoritmo de Decisão (Não repor | Repor) ========================
def algoritmo_decisao_iterativo(estoque_final, limites):
    """Para cada item, decide entre NAO_REPOR ou REPOR e calcula somente o necessário para atingir o limite.

    Retorna (decisoes, pedidos), onde pedidos[item] = max(0, limite - quantidade_atual).
    """
    decisoes = {}
    pedidos = {}
    for item, quantidade in estoque_final.items():
        limite = _obter_limite_num(limites[item])
        pedido = max(0, limite - quantidade)
        pedidos[item] = pedido
        decisoes[item] = 'REPOR' if pedido > 0 else 'NAO_REPOR'

    print("\nDecisões (iterativo):")
    for item in estoque_final.keys():
        print(f"{item}: {decisoes[item]}")
    print("\nPedidos necessários (iterativo):")
    for item, qtd in pedidos.items():
        print(f"{item}: {qtd}")

    return decisoes, pedidos


def algoritmo_decisao_recursivo(estoque_final, limites, decisoes=None, pedidos=None):
    """Versão recursiva do algoritmo de decisão: calcula somente o necessário para atingir o limite."""
    if decisoes is None:
        decisoes = {}
    if pedidos is None:
        pedidos = {}

    if not estoque_final:
        print("\nDecisões (recursivo):")
        for item, acao in decisoes.items():
            print(f"{item}: {acao}")
        print("\nPedidos necessários (recursivo):")
        for item, qtd in pedidos.items():
            print(f"{item}: {qtd}")
        return decisoes, pedidos

    item, quantidade = next(iter(estoque_final.items()))
    restante = dict(estoque_final)
    restante.pop(item)

    limite = _obter_limite_num(limites[item])
    pedido = max(0, limite - quantidade)
    pedidos[item] = pedido
    decisoes[item] = 'REPOR' if pedido > 0 else 'NAO_REPOR'

    return algoritmo_decisao_recursivo(restante, limites, decisoes, pedidos)

# inicio do app
print("\n============== Sistema de Controle de Consumo de Materiais de Laboratório ==============\n")
registrar_consumo(estoque, consumo)

print("\n! ======== Modelo Iterativo ======== !")
print("\nEstoque Final:")
atualizar_estoque_final_iterativo(consumo, estoque)
print("\nLimites de Reposição:")
limites_iter = atualiza_limites_reposicao_iterativo(historicos_consumos)
print("\nEstado do Estoque:")
define_estado_reposicao_estoque_iterativo(estoque_final_iterativo, limites_iter)


print("\n! ======== Modelo Recursivo com memorização ======== !")
print("\nEstoque Final:")
atualizar_estoque_final_recursivo(consumo, estoque, estoque_final_recursivo)
print("\nLimites de Reposição:")
limites_rec = atualiza_limites_reposicao_recursivo(historicos_consumos)
print("\nEstado do Estoque:")
define_estado_reposicao_estoque_recursivo(estoque_final_recursivo, limites_rec)

# ======================== Execução do Algoritmo de Decisão ========================
print("\n! ======== Algoritmo de Decisão ======== !")
algoritmo_decisao_iterativo(estoque_final_iterativo, limites_iter)
algoritmo_decisao_recursivo(estoque_final_recursivo, limites_rec)

print("\n============================ Fim do Programa ============================\n")
