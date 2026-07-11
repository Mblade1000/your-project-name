import random
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event  # Imported for event tracking

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        # Draw a white outline circle using our custom position and radius
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        # Move in a linear trajectory based on velocity and delta time
        self.position += self.velocity * dt

    def split(self) -> None:
        # 1. Instantly eliminate this specific asteroid instance
        self.kill()

        # 2. Early exit if this was a small asteroid
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # 3. Handle telemetry tracking
        log_event("asteroid_split")

        # 4. Generate random trajectory angle between 20 and 50 degrees
        random_angle = random.uniform(20, 50)

        # 5. Rotate velocities in opposite directions
        vector_one = self.velocity.rotate(random_angle)
        vector_two = self.velocity.rotate(-random_angle)

        # 6. Calculate smaller fragmented radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 7. Spawn the two smaller fragment objects at the current position
        fragment_one = Asteroid(self.position.x, self.position.y, new_radius)
        fragment_two = Asteroid(self.position.x, self.position.y, new_radius)

        # 8. Set higher velocities on the new fragments (scaled up by 1.2)
        fragment_one.velocity = vector_one * 1.2
        fragment_two.velocity = vector_two * 1.2
