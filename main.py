import os
import pygame

# Initialize pygame early before other imports to prevent loading issues
pygame.init()
pygame.mixer.init()

from settings import Settings
from audio import AudioManager
from graphics import GraphicsSynth
from scenes import SceneManager, MainMenuScene

def main():
    # 1. Setup asset directories
    assets_dir = "assets"
    images_dir = os.path.join(assets_dir, "images")
    sounds_dir = os.path.join(assets_dir, "sounds")
    fonts_dir = os.path.join(assets_dir, "fonts")
    
    for directory in [assets_dir, images_dir, sounds_dir, fonts_dir]:
        if not os.path.exists(directory):
            os.makedirs(directory)

    # 2. Generate assets dynamically if they do not exist
    print("Verifying and generating game assets. Please wait...")
    GraphicsSynth.generate_all_assets(images_dir)
    
    # 3. Load Settings
    settings = Settings()

    # 4. Set Display mode
    pygame.display.set_caption("River Crossing: Rescue Mission")
    if settings.fullscreen:
        screen = pygame.display.set_mode((settings.width, settings.height), pygame.FULLSCREEN)
    else:
        screen = pygame.display.set_mode((settings.width, settings.height))

    # Try setting window icon if player sprite exists
    player_icon_path = os.path.join(images_dir, "player.png")
    if os.path.exists(player_icon_path):
        try:
            icon_surf = pygame.image.load(player_icon_path)
            pygame.display.set_icon(icon_surf)
        except Exception:
            pass

    # 5. Create Audio Manager (this generates sounds dynamically if needed)
    audio_mgr = AudioManager(settings, sounds_dir=sounds_dir)

    # 6. Create Scene Manager & set initial scene
    scene_mgr = SceneManager(settings, audio_mgr)
    scene_mgr.set_screen(screen)
    scene_mgr.change_scene(MainMenuScene(scene_mgr), fade=False)

    # 7. Game loop clock
    clock = pygame.time.Clock()
    running = True

    print("Game initialized successfully! Starting rescue operation.")
    while running:
        # Process Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                settings.current_language = "MS" if settings.current_language == "EN" else "EN"
                audio_mgr.play_sfx("click")
                settings.save()
            else:
                scene_mgr.handle_event(event)

        # Update Logic
        scene_mgr.update()

        # Render Frame
        scene_mgr.draw()

        # Flip screen and cap FPS
        pygame.display.flip()
        clock.tick(settings.fps)

    # Cleanup and Exit
    settings.save()
    pygame.quit()

if __name__ == "__main__":
    main()
