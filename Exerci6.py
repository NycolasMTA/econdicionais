dia = int(input("Digite o dia (1-31): "))
mes = int(input("Digite o mês (1-12): "))
ano = int(input("Digite o ano (1900-2026): "))

valido = True

if ano < 1900 or ano > 2026:
    valido = False

if mes < 1 or mes > 12:
    valido = False

if mes == 2:  
    bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
    if bissexto:
        diasMax = 29
    else:
        diasMax = 28
elif mes in [4, 6, 9, 11]:
    diasMax = 30
else: 
    diasMax = 31

if dia < 1 or dia > diasMax:
    valido = False

if valido:
    print(f"\nDATA VÁLIDA! {dia}/{mes}/{ano}")
else:
    print("\nDATA INVÁLIDA!")