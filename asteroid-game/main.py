import pygame
from pygame.time import Clock

from constants import *
from logger import log_state
from player import *

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.time.Clock()
    dt = 0
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        player.draw(screen)
        pygame.display.flip()
        clock = pygame.time.Clock()
        clock.tick(60)
        dt = clock.tick(60) / 1000

        player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
        player.draw(screen)



if __name__ == "__main__":
    main()
