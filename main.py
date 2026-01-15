import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
#    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
#    print(f"Screen width: {SCREEN_WIDTH}")
#    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    dt = 0
    clock = pygame.time.Clock()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)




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

        #creates delta time for FPS and Ressource calculations
        delta = clock.tick(60)
        dt = delta / 1000

if __name__ == "__main__":
    main()
