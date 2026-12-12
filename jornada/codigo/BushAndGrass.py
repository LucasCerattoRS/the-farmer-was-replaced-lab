while True:
	if can_harvest():
		harvest()
		plant(Entities.Bush)
		move(North)
		harvest()
		move(North)
		harvest()
		plant(Entities.Bush)
		move(North)