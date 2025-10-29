import pandas as pd
import random

# --- 1. Criar lista de alunos ---
alunos = ["Ana", "Bruno", "Carla", "Diego", "Eduarda", "Felipe", "Giovana"]

# --- 2. Gerar notas aleatórias entre 0 e 10 ---
dados = {
    "Aluno": alunos,
    "Nota1": [round(random.uniform(0, 10), 1) for _ in alunos],
    "Nota2": [round(random.uniform(0, 10), 1) for _ in alunos],
    "Nota3": [round(random.uniform(0, 10), 1) for _ in alunos]
}

# --- 3. Criar o DataFrame ---
df = pd.DataFrame(dados)

# --- 4. Calcular a média ---
df["Média"] = df[["Nota1", "Nota2", "Nota3"]].mean(axis=1).round(2)

# --- 5. Definir a situação ---
df["Situação"] = df["Média"].apply(lambda x: "Aprovado" if x >= 6 else "Reprovado")

# --- 6. Mostrar os resultados ---
print("=== BOLETIM ESCOLAR ===\n")
print(df)

# --- 7. Mostrar o melhor aluno ---
melhor_aluno = df.loc[df["Média"].idxmax()]
print("\n🏆 Melhor aluno:")
print(f"Nome: {melhor_aluno['Aluno']}")
print(f"Média: {melhor_aluno['Média']:.2f}")
print(f"Situação: {melhor_aluno['Situação']}")

# --- 8. Mostrar a média geral da turma ---
media_geral = df["Média"].mean().round(2)