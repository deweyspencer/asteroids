import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField

def main():
    #---- Game infra init ----
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    muh_clock = pygame.time.Clock()
    dt = 0 # delta time (everything udates with the duration of current time slice)

    #---- Entity plumbing (groups and class mapping)----
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)

    #---- Instantiate entities ----
    muh_player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    muh_AstFld = AsteroidField()

    #---- Starting Msg ----
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #---- Main Loop ----
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for rock in asteroids:
            if rock.collides_with(muh_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(rock):
                    log_event("asteroid_shot")
                    shot.kill()
                    rock.split()
        for stuff in drawable:
            stuff.draw(screen)
        pygame.display.flip()
        dt = muh_clock.tick(60)/1000

if __name__ == "__main__":
    main()
