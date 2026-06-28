import pygame

class Player:
    def __init__(self, x, y, sprite_path):
        # Using a slightly smaller hitbox (e.g., 32x32) inside the 48x48 visual grid for smoother movement near corners
        self.rect = pygame.Rect(x + 8, y + 8, 32, 32)
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.speed = 3.5 # pixels per frame (assuming 60 FPS)
        
        # Load sprite
        self.sprite = pygame.image.load(sprite_path)
        self.walk_sound_timer = 0
        self.walk_sound_delay = 20 # frames between walk sounds (approx 330ms at 60 FPS)

    def handle_input(self, keys):
        dx = 0
        dy = 0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx = -1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx = 1
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy = -1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy = 1
            
        # Diagonal movement normalization to prevent double speed
        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071
            
        return dx, dy

    def update(self, dx, dy, obstacles, audio_mgr):
        # Move X axis and resolve collisions
        if dx != 0:
            self.x += dx * self.speed
            self.rect.x = int(self.x)
            for obs in obstacles:
                if self.rect.colliderect(obs):
                    if dx > 0:
                        self.rect.right = obs.left
                    elif dx < 0:
                        self.rect.left = obs.right
                    self.x = float(self.rect.x)

        # Move Y axis and resolve collisions
        if dy != 0:
            self.y += dy * self.speed
            self.rect.y = int(self.y)
            for obs in obstacles:
                if self.rect.colliderect(obs):
                    if dy > 0:
                        self.rect.bottom = obs.top
                    elif dy < 0:
                        self.rect.top = obs.bottom
                    self.y = float(self.rect.y)

        # Handle footstep sound triggers
        if dx != 0 or dy != 0:
            self.walk_sound_timer += 1
            if self.walk_sound_timer >= self.walk_sound_delay:
                audio_mgr.play_sfx("walk")
                self.walk_sound_timer = 0
        else:
            # Ready to play footstep immediately on keypress
            self.walk_sound_timer = self.walk_sound_delay

    def draw(self, surface):
        # Draw the sprite centered over the hitbox
        sprite_x = self.rect.x - 8
        sprite_y = self.rect.y - 8
        surface.blit(self.sprite, (sprite_x, sprite_y))
        
        # Optional: draw hitbox for debugging (leave commented out for production)
        # pygame.draw.rect(surface, (255, 0, 0), self.rect, 1)
