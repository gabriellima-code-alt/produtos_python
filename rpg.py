itens_rpg = [
    {"nome": "Espada de Aço", "categoria": "Armas", "preco": 250},
    {"nome": "Poção de Cura", "categoria": "Consumiveis", "preco": 50},
    {"nome": "Escudo de Carvalho", "categoria": "Defesa", "preco": 120},
    {"nome": "Cajado Arcano", "categoria": "Magico", "preco": 500},
    {"nome": "Adaga de Ferro", "categoria": "Armas", "preco": 80},
    {"nome": "Armadura de Placas", "categoria": "Defesa", "preco": 850},
    {"nome": "Anel da Invisibilidade", "categoria": "Magico", "preco": 1200},
    {"nome": "Elixir de Mana", "categoria": "Consumiveis", "preco": 75}
]

def filtrar_categoria(lista, categoria):
    resultado = []
    for item in lista:
        if item["categoria"] == categoria:
            resultado.append(item)
    return resultado

def filtrar_preco_minimo(lista, preco_min):
    resultado = []
    for item in lista:
        if item["preco"] > preco_min:
            resultado.append(item)
    return resultado

def adicionar_item(lista):
    print("\n--- Forja de Itens (Novo Item) ---")
    nome = input("Nome do item: ")
    cat = input("Categoria (Armas/Defesa/Magico/Consumiveis): ")
    preco = float(input("Preço em Moedas de Ouro: "))
    novo = {"nome": nome, "categoria": cat, "preco": preco}
    lista.append(novo)
    print(f"O item '{nome}' foi forjado com sucesso!")

def mostra_inventario(lista):
    if not lista:
        print("O inventário está vazio!")
    else:
        print(f"{'ITEM':<25} | {'CATEGORIA':<15} | {'PREÇO (OURO)'}")
        print("-" * 55)
        for item in lista:
            print(f" {item['nome']:<25} | {item['categoria']:<15} | {item['preco']} GP")

# --- EXECUÇÃO DO PROGRAMA DE RPG ---

# 1. O ferreiro adiciona um novo item ao estoque
adicionar_item(itens_rpg)

print("\n=== ESTOQUE DA LOJA DE AVENTURAS ===")
mostra_inventario(itens_rpg)

print("\n=== ITENS LENDÁRIOS (ACIMA DE 300 GP) ===")
lendarios = filtrar_preco_minimo(itens_rpg, 300)
mostra_inventario(lendarios)

print("\n=== ARSENAL DE ARMAS CARAS (ACIMA DE 150 GP) ===")
armas = filtrar_categoria(itens_rpg, "Armas")
arsenal_elite = filtrar_preco_minimo(armas, 150)
mostra_inventario(arsenal_elite)