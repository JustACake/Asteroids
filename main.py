import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
#    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
#    print(f"Screen width: {SCREEN_WIDTH}")
#    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_HEIGHT, SCREEN_WIDTH))
    dt = 0
    clock = pygame.time.Clock()

    while True:
        # logging to game_state.jsonl
        log_state()
        
        #handles events during the program run
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #draws on the screen    
        screen.fill("black")
        pygame.display.flip()

        #creates delta time for FPS and Ressource calculations
        delta = clock.tick(60)
        dt = delta / 1000

if __name__ == "__main__":
    main()
