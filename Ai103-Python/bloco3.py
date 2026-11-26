valor_texto = input("Quanto você tem em dolar ? US$")

print(type(valor_texto))

print("10" + "5")
print(int("10") + int("5"))

dolar = float(valor_texto)

cotacao = float(input("Cotação do dolar hoje: R$ "))

reais = dolar * cotacao

print(f"US$ {dolar:2f} = R$ {reais:.2f}")

print(f"Arredondado: R$ {round(reais)}")

print(int(7.9))
print(str(2026) + " è o ano")
print("A", "B", "c", sep=" | ", end="!\n")
