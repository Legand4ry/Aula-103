nome = input("Nome do aluno:")
n1 = float(input("Nota 1:"))
n2 = float(input("Nota 2:"))
n3 = float(input("Nota 3:"))

media = (n1 + n2 + n3) / 3

print(f"\nAluno: {nome}")
print(f"Média: {media:.2f}")

if media >= 7: 
    print("Situação: Aprovado")
elif media >= 5:
    print("Situação: Reculperação")
else:
    print("Situação: Reprovado")
    