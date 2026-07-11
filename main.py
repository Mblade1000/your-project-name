import os
import sys  # Imported to allow clean game exit
import time
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event  # Imported log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot  # Imported the new Shot class

def main():
    # os.environ["SDL_VIDEODRIVER"] = "dummy"
    pygame.init()
    
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0.0
    
    # 1. Create empty groups before the game loop
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()  # Created empty shots group

    # 2. Add the Player class to the containers
    Player.containers = (updatable, drawable)
    
    # 3. Add the Asteroid class to its containers
    Asteroid.containers = (asteroids, updatable, drawable)
    
    # 4. Add AsteroidField to its containers (updatable only)
    AsteroidField.containers = (updatable,)

    # 5. Add the Shot class to its tracking containers
    Shot.containers = (shots, updatable, drawable)
    
    # 6. Spawn player in the center of the screen (now joins groups automatically)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    # 7. Instantiate the field generator object
    asteroid_field = AsteroidField()
    
    while True:
        frame_start = time.time()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
                
        # 4. Update all objects in the updatable group (Player, Asteroids, AsteroidField, and Shots)
        updatable.update(dt)
        
        # Check for collisions immediately after movement updates
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
                
            # Nested loop to check if any active shots hit this asteroid
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()  # Call the new split() routine instead of kill()
                    shot.kill()       # Instantly removes bullet from all groups
                
        screen.fill("black")
        
        # 5. Loop over all drawables and render them individually
        for obj in drawable:
            obj.draw(screen)
        
        pygame.display.flip()
        
        # 6. Log the updated state AFTER the changes occurred
        log_state()
        
        dt = clock.tick(60) / 1000
        
        if os.environ.get("SDL_VIDEODRIVER") == "dummy":
            frame_duration = time.time() - frame_start
            target_duration = 1.0 / 60.0
            if frame_duration < target_duration:
                time.sleep(target_duration - frame_duration)

if __name__ == "__main__":
    main()
