# Bush em toda a fazenda, em qualquer tamanho.
# Bush rende Wood; a grama volta sozinha e dá Hay quando colhida.

while True:  # repete a fazenda inteira para sempre

	for i in range(get_world_size()):  # uma volta por coluna

		for j in range(get_world_size()):  # uma volta por casa da coluna
			if can_harvest():  # só colhe se estiver pronto
				harvest()
				plant(Entities.Bush)  # replanta (se a casa era grama, vira bush)
			move(North)  # fora do if: anda mesmo sem colher, mantém o ritmo

		move(East)  # coluna acabou, próxima

# Para alternar bush/grama precisamos saber se j é par ou ímpar.
# Isso pede operador (% ou ==), que ainda não está liberado.
# Quando liberar: if j % 2 == 0: plant(Entities.Bush)
