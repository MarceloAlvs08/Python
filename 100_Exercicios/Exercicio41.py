print("=" * 60)
print("Exercício 41 — Tabuada de um número")
print("Leia um número inteiro e mostre sua tabuada de 1 até 10.")
print("=" * 60)
print()

numero = int(input("Digite um numero: "))

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
