import pygame
from circleshape import CircleShape
from constants import (
    PLAYER_RADIUS, 
    LINE_WIDTH, 
    PLAYER_TURN_SPEED, 
    PLAYER_SPEED, 
    PLAYER_SHOOT_SPEED,
    PLAYER_SHOOT_COOLDOWN_SECONDS  # Imported the cooldown constant
)
from shot import Shot

class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        # Initialize the shot cooldown timer tracker
        self.shoot_timer = 0.0

    def rotate(self, dt: float) -> None:
        # Increase the rotation angle based on speed and time elapsed
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        # Start with a unit vector pointing straight down
        unit_vector = pygame.Vector2(0, 1)
        
        # Rotate the vector to match the ship's orientation
        rotated_vector = unit_vector.rotate(self.rotation)
        
        # Calculate the distance moved this frame using speed and delta time
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        
        # Add the vector to the player's position
        self.position += rotated_with_speed_vector

    def shoot(self) -> None:
        # If the weapon is on cooldown, block the shot and exit early
        if self.shoot_timer > 0:
            return

        # Set the timer restriction to enforce the rate limit
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        # Create a new Shot instance at the player's current position
        shot = Shot(self.position.x, self.position.y)
        
        # Start with a baseline unit vector pointing forward/down
        direction = pygame.Vector2(0, 1)
        
        # Match the vector orientation with the ship's heading
        rotated_direction = direction.rotate(self.rotation)
        
        # Multiply by speed to determine the bullet's continuous velocity vector
        shot.velocity = rotated_direction * PLAYER_SHOOT_SPEED

    def update(self, dt: float) -> None:
        # Decrease the shoot timer tracker by elapsed delta time
        self.shoot_timer -= dt

        keys = pygame.key.get_pressed()

        # Steering controls
        if keys[pygame.K_a]:
            # Multiplying by -1 reverses dt to turn counter-clockwise
            self.rotate(-dt)
            
        if keys[pygame.K_d]:
            # Normal dt turns clockwise
            self.rotate(dt)    

        # Forward and backward movement controls
        if keys[pygame.K_w]:
            self.move(dt)
            
        if keys[pygame.K_s]:
            # Reversing dt moves the ship backward
            self.move(-dt)

        # Shooting controls
        if keys[pygame.K_SPACE]:
            self.shoot()

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
