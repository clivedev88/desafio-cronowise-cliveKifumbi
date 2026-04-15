#1.1: Fila de processamento
# def ordenarPorTimestamp(lista):
#     for i in range(len(lista)):
#         for j in range( i + 1, len(lista)):
#             if lista[i]["timestamp"] > lista[j]["timestamp"]:
#                 lista[i], lista[j] = lista[j], lista[i]

# def ordenarSolicitacoes (solicitacoes):
#     urgentes = [] 
#     normais = []
    
#     for solicitacao in solicitacoes:
#         if solicitacao["tipo"] == "URGENTE":
#             urgentes.append(solicitacao)
#         else:
#             normais.append(solicitacao)

#     ordenarPorTimestamp(urgentes)
#     ordenarPorTimestamp(normais)

#     return [s["id"] for s in urgentes + normais]


# solicitacoes = [
#     { "id": 1, "tipo": "NORMAL", "timestamp": 10 },
#     { "id": 2, "tipo": "URGENTE", "timestamp": 20 },
#     { "id": 3, "tipo": "NORMAL", "timestamp": 15 },
#     { "id": 4, "tipo": "URGENTE", "timestamp": 5 }
# ]


# print(ordenarSolicitacoes(solicitacoes))



#1.2:  Detec;ão de anomalia:

# def verificar_alertas(tempos):
#     for i in range(len(tempos) - 2):
#         if tempos[i] > 2000 and tempos[i + 1] > 2000 and tempos[i + 2] > 2000: 
#             return i + 2
#     return None

# tempos = [300, 2100, 2300, 2500, 400, 2100, 2800, 2200]

# print(verificar_alertas(tempos))

#1.3Pergunta conceitual:

# O set não permite elementos repetidos, portanto é mais rápido. Enquanto na lista seria necessário comparar o CPF escolhido com todos os da lista, no set, por não permitir duplicados, é mais rápido.

#BLOCO 2:
# 2.1 O que o código faz?
# A fun;ão consultar_creditos() recebe uma string "cpf_hash" e um inteiro "tentativa". Em seguida, tentafazer a fun;ao "_chamar_servico_externo" usando "cpf_hash". Caso dê certro, retorna "OK" e "dados". em caso de erro permanente, retorna "ERRO_PERMANENTE", em caso de erro temporário , após quantidade de tentativas atingir "MAX_TENTATIVAS" = 3, retorna "ERRO_TEMPORARIO_ESGOTADO"

# 2.2 Rastreando a execu;ão
# - a fun;ão é chamada 4 vezes, pois o erro é exibido quando atinge um valor maior ou igual a 3 de tentativas.
# - o tempo de espera é de "ESPERA_BASE"=2segundos
# - o retorno é um objeto do tipo:
# {
#     "status": "ERRO_TEMPORARIO_ESGOTADO",
#     "dados": None
# }

# 2.3 Identificando o problema:
# - Nesse código, a fun;ão "consultar_credito" é chamada novamente dentro dela mesma após o erro do tipo "TEMPORARIO". Isso pode causar um loop infinito, já que não há nada impedindo ou a parando.
# -O certo seria, usar o "MAX_TENTATIVAS" dentro de um loop simples  para retornar o erro e parar a fun;ao.

# 2.4 Proposta de Melhoria
# Inicialmente, o código define que vai esperar 2 segundos para a próxima tentativa. com o timeout de 30 segundos, todas as tentativas serão feitas dentro desse novo tempo.
# Precisarei definir o timeout e calcular o tempo total e verificar se [e igual a 30 segundos. caso chegue ao valor ou ultraapasse, retornar um erro. 

# BLOCO 3:

# 3.1 Java: E
# - o primeiro "println" retorna "true", pois a quantidade de tentativas máximas foi definida em "MAX_TENTATIVAS"=3 e o if define que ainda é um "ERRO_TEMPORARIO" enquanto não for >= MAX_TENTATIVAS.maxo segundo "println" retorna "false", pois atingiu a terceira tentativa (limite definido em "MAX_TENTATIVAS"=3).
# - O estado final será "status":"FALHA_DEFINITIVA" e "tentativas":3.

# 3.2 React/Typescript: 
# (a) na primeira renderiza;ão, aparece "Carregando...", pois o "loading" tem como valor inicial "true".
# (b) quando mudamos de "tenant-a" para "tenant-b", é a fun;ão "carregar" é chamada, pelo "useEffect", fazendo a requisi;ão da API. Portanto, aparece novamente "Carregando" enquanto carrega dados. quando a API retornar os dados, eles serão exibidos
# (c) Não identifiquei o bug visual. Mas vou pesquisar sobre.