# Travessia da fazenda inteira: coluna por coluna, sem parar.

while True:  # repete a fazenda inteira para sempre

	for i in range(get_world_size()):  # i = a coluna da vez (roda 1x por coluna)

		for j in range(get_world_size()):  # j = a casa da coluna (roda 1x por casa)
			if can_harvest():  # colher antes de estar pronto destrói a planta
				harvest()
			move(North)  # sobe uma casa

		# aqui o for de dentro já acabou: a coluna está completa
		move(East)  # vai para a próxima coluna (roda 1x por coluna)
