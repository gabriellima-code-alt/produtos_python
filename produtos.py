produtos = [
    {"nome": "Teclado", "categoria": "Perifericos", "preco": 190},
    {"nome": "Mouse", "categoria": "Perifericos", "preco": 120},
    {"nome": "Monitor", "categoria": "Monitores", "preco": 850},
    {"nome": "Headset Wireless", "categoria": "Audio", "preco": 350},
    {"nome": "Webcam Full HD", "categoria": "Video", "preco": 280},
    {"nome": "SSD 1TB", "categoria": "Hardware", "preco": 450},
    {"nome": "Memoria RAM 16GB", "categoria": "Hardware", "preco": 320},
    {"nome": "Cadeira Ergonômica", "categoria": "Moveis", "preco": 1200}
]

def filtrar_categoria(lista, categoria):
    resultado = []
    for produto in lista:
        if produto["categoria"] == categoria:
            resultado.append(produto)
    return resultado

def filtrar_preco(lista, preco_max):
    resultado = []
    for produto in lista:
        if produto["preco"] <= preco_max:
            resultado.append(produto)
    return resultado

def filtrar_preco_minimo(lista, preco_min):
    resultado = []
    for produto in lista:
        if produto["preco"] > preco_min:
            resultado.append(produto)
    return resultado

def mostra(lista):
    if not lista:
        print("Nenhum produto encontrado")
    else:
        for produto in lista:
            print(f" {produto['nome']:<18} | {produto['categoria']:<12} | R$ {produto['preco']}")

def calcular_total(lista):
    total = 0
    for produto in lista:
        total += produto["preco"]
    return total
def buscar_por_nome(lista, nome):
    resultado = []
    for produto in lista:
        if produto ['nome'] == nome:
            resultado.append(produto)
    mostra(resultado)

buscar_por_nome(produtos, input("Nome do Produto: "))

print("=== TODOS OS PRODUTOS ===")
mostra(produtos)

print("\n=== CATEGORIA: Perifericos ===")
perifericos = filtrar_categoria(produtos, "Perifericos")
mostra(perifericos)

print("\n=== PREÇO ATÉ R$ 150 ===")
baratos = filtrar_preco(produtos, 150)
mostra(baratos)

print("\n=== PERIFÉRICOS ATÉ R$ 150 ===")
perifericos = filtrar_categoria(produtos, "Perifericos")
resultado = filtrar_preco(perifericos, 150)
mostra(resultado)

print("\n=== PREÇOS ACIMA DE R$ 150 ===")
caros = filtrar_preco_minimo(produtos, 150)
mostra(caros)

print("\n=== HARDWARES ACIMA DE R$ 150 ===")
hardwares = filtrar_categoria(produtos, "Hardware")
resultado_hardware = filtrar_preco_minimo(hardwares, 150)
mostra(resultado_hardware)

print("\n=== RESUMO FINANCEIRO ===")
todos_hardware = filtrar_categoria(produtos, "Hardware")
valor_hardware = calcular_total(todos_hardware)

print(f"Total em estoque (Hardware): R$ {valor_hardware}")
print(f"Total geral do catálogo: R$ {calcular_total(produtos)}")