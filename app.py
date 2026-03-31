# Classificador de metas
# Autor: Rodolfo Augusto Aguiar

# Entrada
meta = float(input("Digite a porcentagem da meta (0 a 100%): "))

# Validação e Nova Entrada
if meta < 0 or meta > 100:
    print("Erro: Por favor, digite um valor entre 0 e 100.")
    float(input("Digite a porcentagem da meta (0 a 100%): "))

 # Classificação
if meta >= 100:
    print("Excelente! Bateu a meta e ganhou bônus.")
elif meta >= 80:
    print("Muito bom! Quase lá, mantenha o foco.")
elif meta >= 50:
    print("Atenção: Desempenho regular. Precisa de melhoria.")
else:
    print("Alerta: Desempenho abaixo do esperado. Procure o gestor.")

# Fim