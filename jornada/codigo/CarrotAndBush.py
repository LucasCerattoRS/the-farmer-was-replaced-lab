# Só vale para fazenda de lado 3: o padrão (cenoura, bush, cenoura) está escrito na mão.
# Regra de ouro: cada casa é tratada UMA vez por volta, e o move() fica FORA dos if.

# Fase 1: arar e plantar, coluna por coluna.
# Sem "for j": uma volta do for i já cobre as 3 casas da coluna.
for i in range(get_world_size()):
	till()  # casa A: ara (grama vira solo)
	plant(Entities.Carrot)
	move(North)

	plant(Entities.Bush)  # casa B: sem till, bush cresce na grama
	move(North)

	till()  # casa C: ara
	plant(Entities.Carrot)
	move(North)  # 3 passos: dá a volta e volta pra casa A

	move(East)  # coluna pronta, vai pra próxima

# Fase 2: colher e replantar a MESMA coisa que havia em cada casa.
while True:
	for i in range(get_world_size()):  # uma volta por coluna

		if can_harvest():  # casa A
			harvest()
			plant(Entities.Carrot)
		move(North)  # fora do if: anda mesmo sem colher

		if can_harvest():  # casa B
			harvest()
			plant(Entities.Bush)
		move(North)

		if can_harvest():  # casa C
			harvest()
			plant(Entities.Carrot)
		move(North)

		move(East)
