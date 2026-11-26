nome = "Atlas"
versao = 3
temperatura = 0.7
ativo = True

print(type(nome), type(versao), type(temperatura), type(ativo))
print("Agente {nome} V{version} temperatura={temperatura}")

frase = " Python é a linguagem da IA "

print(frase.strip())
print(frase.strip().upper)
print(frase.strip().lower)
print(frase.strip().title)
print(frase.replace("Python", "Java"))
print(len(frase.strip()))

palavra = "foundry"
print(palavra[0])
print(palavra[-1])
print(palavra[0:4])
print(palavra[::-1])

prompt = "Pesuma este texto em três tópicos"

palavras = prompt.split()
print(len(palavras), palavras)
