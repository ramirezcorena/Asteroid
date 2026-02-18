import sys

import pygame
from pygame.examples.aliens import Shot
from pygame.time import Clock

from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroid import *
from circleshape import *
from asteroidfield import *

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()

    updatable, drawable = pygame.sprite.Group(), pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()


    while True:
        dt = clock.tick(60) / 1000

        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for up in updatable:
            up.update(dt)

        for ast in asteroids:
            if ast.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

            for shot in shots:
                if ast.collides_with(shot):
                    log_event("asteroid_shot")
                    ast.split()
                    shot.kill()

        screen.fill("black")

        for dw in drawable:
            dw.draw(screen)

        pygame.display.flip()


if __name__ == "__main__":
    main()
