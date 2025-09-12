import pygame
from constants import *
import player

def main():
	pygame.init()
	print("Starting Asteroids!")
	print("Screen width:", SCREEN_WIDTH)
	print("Screen height:", SCREEN_HEIGHT)

	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0

	PC = player.Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
	
	while True:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		dt = clock.tick(60) / 1000	

		PC.update(dt)

		screen.fill((0,0,0))

		PC.draw(screen)
		
		pygame.display.flip()

		
	


if __name__ == "__main__":	
    main()
