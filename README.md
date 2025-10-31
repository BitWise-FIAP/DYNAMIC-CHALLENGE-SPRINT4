# Sistema de Controle de Consumo de Insumos (Laboratório)

Este projeto auxilia no registro de consumo diário de insumos (reagentes e descartáveis), atualização do estoque e na definição da necessidade de reposição com base em limites derivados de históricos de consumo.

## O que o projeto faz

- Solicita ao usuário o consumo de cada insumo do estoque atual.
- Calcula o estoque final por dois métodos:
  - Iterativo: varre os itens e subtrai o consumo.
  - Recursivo: processa item a item sem mutar o dicionário original, acumulando resultados.
- Atualiza limites de reposição a partir de históricos:
  - Iterativo: agrupa por insumo (ignora o sufixo de mês) e usa média + 10%.
  - Recursivo: agrega os históricos por insumo e, no caso base, converte em limites numéricos (média + 10%).
- Define o estado de reposição (REPOR ou ESTOQUE OK) comparando o estoque final com os limites calculados.
- Imprime os resultados de cada etapa (consumo registrado, estoque final, limites, estado de reposição).

## Como funciona (visão geral)

- Arquivo principal: `consumo.py`
- Estruturas principais:
  - `estoque`: dicionário com quantidades iniciais por insumo.
  - `consumo`: dicionário preenchido via input do usuário.
  - `historicos_consumos`: dicionário com registros mensais no formato "Nome(mês)": valor.
  - `limites_reposicao`: dicionário com os limites usados para decisão de reposição.

### Fluxo do programa
1. Registro do consumo (`registrar_consumo`):
   - Lê consumo por insumo (validação: 0 ≤ consumo ≤ estoque do item).
2. Estoque final:
   - Iterativo: `atualizar_estoque_final_iterativo` calcula e imprime o estoque final por item.
   - Recursivo: `atualizar_estoque_final_recursivo` calcula e imprime usando chamada recursiva.
3. Limites de reposição:
   - Iterativo: `atualiza_limites_reposicao_iterativo` agrupa históricos por item base e define limite = média + 10%.
   - Recursivo: `atualiza_limites_reposicao_recursivo` agrega recursivamente e, no final, gera limites numéricos.
4. Estado de reposição:
   - Iterativo: `define_estado_reposicao_estoque_iterativo` compara estoque final ao limite (conversão segura para número quando necessário) e imprime REPOR/ESTOQUE OK.
   - Recursivo: `define_estado_reposicao_estoque_recursivo` faz o mesmo de forma recursiva.

## Modelagem em Programação Dinâmica

Nesta solução, usamos as funções atuais para representar os quatro blocos clássicos: Estados, Decisões, Função de Transição e Função Objetivo.

1) Estados (calculando o estado do estoque)
   - O estado é o estoque disponível ao final do período de consumo, por item.
   - Cálculo no código:
     - Versão iterativa: `atualizar_estoque_final_iterativo(consumo, estoque)`
     - Versão recursiva: `atualizar_estoque_final_recursivo(consumo, estoque, estoque_final_recursivo)`
   - Saída: dicionários `estoque_final_iterativo` e `estoque_final_recursivo` com as quantidades restantes.

2) Decisões (algoritmo para saber o quanto repor e se repor)
   - A cada item, existem duas decisões possíveis:
     - Não repor: manter a quantidade atual.
     - Repor: repor apenas o necessário para atingir o limite calculado.
   - Cálculo no código:
     - Iterativo: `algoritmo_decisao_iterativo(estoque_final_iterativo, limites_iter)`
     - Recursivo: `algoritmo_decisao_recursivo(estoque_final_recursivo, limites_rec)`
   - Esses algoritmos imprimem as decisões (REPOR/NAO_REPOR) e os pedidos necessários (quantidade a repor) por item.

3) Função de Transição (recalcular os limites necessários do estoque)
   - Transição aqui representa a atualização dos limites de reposição com base nos históricos (uma política de referência para o próximo período):
     - Iterativo: `atualiza_limites_reposicao_iterativo(historicos_consumos)`
     - Recursivo: `atualiza_limites_reposicao_recursivo(historicos_consumos)`
   - Ambos calculam, por item base (ignorando o sufixo de mês), o novo limite = média(historicos) × 1,1.
   - O helper `_obter_limite_num` garante conversão segura quando surgem listas de históricos.

4) Função Objetivo (maximizar o limite necessário no estoque sem desperdícios)
   - Objetivo prático: satisfazer a necessidade mínima para atingir o limite (evitar faltas) sem ultrapassar — logo, “repor somente o necessário”.
   - Os algoritmos de decisão implementam isso via `pedido = max(0, limite − estoque_atual)` para cada item.
   - Assim, evitamos desperdício (não há sobre-reposição) e garantimos o patamar de referência definido pelos limites.

Observação: Embora não haja uma tabela de custo explícita como em DP clássica, os componentes estão estruturados para modelar o problema na prática: estado (estoque), decisão (repor/quantidade), transição (novos limites), e objetivo (atingir o limite sem excedentes).