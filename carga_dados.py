import datetime

print("Iniciando carga de dados...")

dados = ["cliente1", "", "cliente3", None]

total_processados = 0
total_erros = 0

def validar(dado):
    return dado is not None and dado != ""

for item in dados:
    if validar(item):
        print(f"[OK] Processado: {item}")
        total_processados += 1
    else:
        print("[ERRO] Dado inválido")
        total_erros += 1

print("\nResumo:")
print(f"Processados: {total_processados}")
print(f"Erros: {total_erros}")
print(f"Data: {datetime.datetime.now()}")