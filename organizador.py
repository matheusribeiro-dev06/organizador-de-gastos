import csv
from collections import defaultdict

def categoria(desc):
    desc = desc.upper()
    if "IFOOD" in desc or "MCDONALD" in desc or "PIZZA" in desc or "BURGER" in desc:
        return "Alimentação"
    if "UBER" in desc or "99" in desc or "BOLT" in desc:
        return "Transporte"
    if "NETFLIX" in desc or "SPOTIFY" in desc or "STEAM" in desc or "DISNEY" in desc:
        return "Lazer"
    if "MERCADO" in desc or "SHOPEE" in desc or "AMAZON" in desc:
        return "Compras"
    return "Outros"

totais = defaultdict(float)
total_geral = 0

with open("gastos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        valor = float(linha["valor"])
        cat = categoria(linha["descricao"])
        totais[cat] += valor
        total_geral += valor

print("=== ORGANIZADOR DE GASTOS ===")
for cat, valor in totais.items():
    print(f"{cat}: R$ {valor:.2f}")
print(f"TOTAL: R$ {total_geral:.2f}")