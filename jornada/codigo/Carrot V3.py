# Fase 1: arar a fazenda inteira UMA vez e já plantar.
# till() alterna Grassland <-> Soil, então nunca pode rodar na mesma casa duas vezes.
for i in range(get_world_size()):
	for j in range(get_world_size()):
		till()
		plant(Entities.Carrot)
		move(North)
		plant(Entities.Bush)
		move(North)
		till()
		plant(Entities.Carrot)
	move(East)

# Fase 2: colher e replantar cenoura para sempre.
# O solo continua arado depois do harvest, então aqui não tem till().
while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if can_harvest():
				harvest()
				move(North)
				harvest()
				plant(Entities.Bush)
				move(North)
				harvest()
				plant(Entities.Carrot)
				move(North)
		move(East)
		