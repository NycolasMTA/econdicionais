print("Horário de INÍCIO do jogo:")
horaInicio = int(input("   Hora (0-23): "))
minutoInicio = int(input("   Minuto (0-59): "))

print("\nHorário de TÉRMINO do jogo:")
horaFim = int(input("   Hora (0-23): "))
minutoFim = int(input("   Minuto (0-59): "))

if horaInicio < 0 or horaInicio > 23 or horaFim < 0 or horaFim > 23:
    print("\nERRO: Hora deve estar entre 0 e 23!")
elif minutoInicio < 0 or minutoInicio > 59 or minutoFim < 0 or minutoFim > 59:
    print("\nERRO: Minuto deve estar entre 0 e 59!")
else:
    totalMinutosInicio = horaInicio * 60 + minutoInicio
    totalMinutosFim = horaFim * 60 + minutoFim
    if totalMinutosFim >= totalMinutosInicio:
        duracaoMinutos = totalMinutosFim - totalMinutosInicio
    else:
        duracaoMinutos = (24 * 60 - totalMinutosInicio) + totalMinutosFim
    if duracaoMinutos < 1:
        print("\nERRO: A duração mínima do jogo é de 1 minuto!")
    elif duracaoMinutos > 24 * 60:
        print("\nERRO: A duração máxima do jogo é de 24 horas!")
    else:
        horas = duracaoMinutos // 60
        minutos = duracaoMinutos % 60
        
        print("\n" + "-"*40)
        print(f"O jogo durou {horas} hora(s) e {minutos} minuto(s)")
        print("-"*40)