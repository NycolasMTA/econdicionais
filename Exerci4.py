salario = float(input("Seu salario bruto é de: "))
imposto = 0

if salario <= 2000:
    imposto = 0

elif salario <= 4000:
    imposto = (salario - 2000) * 0.10

elif salario <= 8000:
    imposto = (2000 * 0.10) + (salario - 4000) * 0.20

else:
    imposto = (2000 * 0.10) + (4000 * 0.20) + (salario - 8000) * 0.30

salario_liquido = salario - imposto

print(f"Salário bruto: R$ {salario:.2f}")
print(f"Imposto total: R$ {imposto:.2f}")
print(f"Salário líquido: R$ {salario_liquido:.2f}")