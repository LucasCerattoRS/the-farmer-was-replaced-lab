# Padrão da coluna: bush, grama, bush (fazenda de lado 3).
# O drone dá sempre 3 passos por volta, então o padrão não se desloca.

while True:  # sem fim: quando acaba o último passo, volta pro tile 1 sozinho

	# TILE 1: bush
	if can_harvest():  # só colhe se estiver pronto
		harvest()  # colher sem estar pronto DESTRÓI a planta
		plant(Entities.Bush)  # replanta o bush
	move(North)  # fora do if: anda mesmo se não colheu (mantém o ritmo)

	# TILE 2: grama (nunca plantamos aqui, ela volta sozinha)
	if can_harvest():
		harvest()	
	move(North)

	# TILE 3: bush (igual ao tile 1)
	if can_harvest():
		harvest()
		plant(Entities.Bush)
	move(North)  # com o wrap, esse passo leva de volta ao tile 1
	