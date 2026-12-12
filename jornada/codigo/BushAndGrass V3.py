# Inverso do f1: bush nos cantos (A e C), cenoura no meio (B). Só para lado 3.

# Fase 1: uma coluna por volta do for i. Cada casa é tratada UMA vez.
for i in range(get_world_size()):
	plant(Entities.Bush)  # casa A: bush na grama, sem till
	move(North)

	till()  # casa B: ara e planta cenoura
	plant(Entities.Carrot)
	move(North)

	plant(Entities.Bush)  # casa C: bush na grama, sem till
	move(North)  # 3 passos: o mapa dá a volta e volta pra casa A

	move(East)  # coluna pronta, próxima

# Fase 2: colhe só se estiver pronto e replanta a MESMA coisa daquela casa.
while True:
	for i in range(get_world_size()):

		if can_harvest():  # casa A
			harvest()
			plant(Entities.Bush)
		move(North)  # fora do if: anda mesmo sem colher

		if can_harvest():  # casa B
			harvest()
			plant(Entities.Carrot)
		move(North)

		if can_harvest():  # casa C
			harvest()
			plant(Entities.Bush)
		move(North)

		move(East)
