# O sistema deve ler a média e a frequência do aluno. 
# Ele será aprovado se tiver média ≥ 7 e frequência ≥ 75%. 
# Caso contrário, estará reprovado. Mostre a situação final.
media=int(input("digite sua media"))
frequencia=int(input("digite sua frequencia"))
if media>=7:
    print("Aprovado")
elif frequencia>=75:
    print("Aprovado")
else:
    print("Reprovado")

    