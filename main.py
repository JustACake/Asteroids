import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    dt = 0
    clock = pygame.time.Clock()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    field = AsteroidField()

    Shot.containers = (shots, updatable, drawable)
    

    while True:
        # logging to game_state.jsonl
        log_state()
        
        #handles events during the program run
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #draws on the screen    
        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)
        updatable.update(dt)
        pygame.display.flip()

        #check collision
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collision_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        #check collision
        for asteroid in asteroids:
            if asteroid.collision_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        #creates delta time for FPS and Ressource calculations
        delta = clock.tick(60)
        dt = delta / 1000

if __name__ == "__main__":
    main()
