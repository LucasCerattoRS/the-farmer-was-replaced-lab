while True:
	if can_harvest():
		harvest()
		move(North)
	else:
		change_hat(Hats.Gray_Hat)