import pygame
import sys
import time
import os

from player import Player
from levels import LevelData
from puzzle import RaftPuzzle
from ui import Button, Slider, Toggle, DialoguePopup, wrap_text, translate

class Scene:
    def __init__(self, manager):
        self.manager = manager

    def tr(self, key):
        return translate(key, self.manager.settings.current_language)

    def handle_event(self, event):
        pass

    def update(self):
        pass

    def draw(self, surface):
        pass


class SceneManager:
    def __init__(self, settings, audio_mgr):
        self.settings = settings
        self.audio_mgr = audio_mgr
        self.screen = None
        self.current_scene = None
        
        # Transitions
        self.transitioning = False
        self.transition_alpha = 0
        self.next_scene = None
        self.transition_direction = 1 # 1: fade to black, -1: fade from black
        self.transition_speed = 350 # alpha per second

        self.last_time = time.time()

    def set_screen(self, screen):
        self.screen = screen

    def change_scene(self, new_scene, fade=True):
        if not fade:
            self.current_scene = new_scene
            return

        if self.transitioning:
            return

        self.transitioning = True
        self.next_scene = new_scene
        self.transition_alpha = 0
        self.transition_direction = 1

    def update(self):
        current_time = time.time()
        dt = current_time - self.last_time
        self.last_time = current_time

        # Update transition
        if self.transitioning:
            self.transition_alpha += self.transition_direction * self.transition_speed * dt
            if self.transition_direction == 1:
                if self.transition_alpha >= 255:
                    self.transition_alpha = 255
                    self.current_scene = self.next_scene
                    self.transition_direction = -1
            else:
                if self.transition_alpha <= 0:
                    self.transition_alpha = 0
                    self.transitioning = False
                    self.next_scene = None
        else:
            if self.current_scene:
                self.current_scene.update(dt)

    def draw(self):
        if self.current_scene:
            self.current_scene.draw(self.screen)

        # Draw transition overlay
        if self.transitioning and self.transition_alpha > 0:
            overlay = pygame.Surface((self.settings.width, self.settings.height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, int(self.transition_alpha)))
            self.screen.blit(overlay, (0, 0))

    def handle_event(self, event):
        if self.transitioning:
            return
        if self.current_scene:
            self.current_scene.handle_event(event)


# ----------------------------------------------------
# MAIN MENU SCENE
# ----------------------------------------------------
class MainMenuScene(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.manager.audio_mgr.play_music("menu")
        
        # Setup buttons
        w, h = self.manager.settings.width, self.manager.settings.height
        btn_width = 240
        btn_height = 48
        start_x = (w - btn_width) // 2
        start_y = 300
        spacing = 65

        self.buttons = [
            Button(start_x, start_y, btn_width, btn_height, "Start Mission", self.start_game, color=(255, 100, 0), hover_color=(255, 130, 30)),
            Button(start_x, start_y + spacing, btn_width, btn_height, "Instructions", self.show_instructions),
            Button(start_x, start_y + spacing * 2, btn_width, btn_height, "Settings", self.show_settings),
            Button(start_x, start_y + spacing * 3, btn_width, btn_height, "Credits", self.show_credits),
            Button(start_x, start_y + spacing * 4, btn_width, btn_height, "Exit Game", self.quit_game, color=(200, 50, 50), hover_color=(230, 70, 70))
        ]

        self.btn_lang = Button(w - 170, 20, 150, 40, f"Language: {self.manager.settings.current_language}", self.toggle_language, color=(50, 50, 50), hover_color=(70, 70, 70))

        # Animated elements: flowing water at the bottom and scrolling clouds
        self.water_scroll = 0.0
        self.cloud_x1 = 100.0
        self.cloud_x2 = 600.0
        
        self.title_font = pygame.font.Font(None, 64)
        self.subtitle_font = pygame.font.Font(None, 28)

    def start_game(self):
        # Starts level 1 introduction
        self.manager.change_scene(LevelExplanationScene(self.manager, 0))

    def show_instructions(self):
        self.manager.change_scene(InstructionsScene(self.manager))

    def show_settings(self):
        self.manager.change_scene(SettingsScene(self.manager, self))

    def show_credits(self):
        self.manager.change_scene(CreditsScene(self.manager))

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def toggle_language(self):
        settings = self.manager.settings
        settings.current_language = 'MS' if settings.current_language == 'EN' else 'EN'
        settings.save()

    def handle_event(self, event):
        for btn in self.buttons:
            btn.handle_event(event, self.manager.audio_mgr)
        self.btn_lang.handle_event(event, self.manager.audio_mgr)

    def update(self, dt):
        # Update animations
        self.water_scroll = (self.water_scroll + 50 * dt) % 1024
        self.cloud_x1 = (self.cloud_x1 + 15 * dt) % 1100 - 100
        self.cloud_x2 = (self.cloud_x2 + 25 * dt) % 1100 - 100

    def draw(self, surface):
        surface.fill((110, 200, 90)) # Green landscape background
        
        # Draw flowing water band at the bottom (height 120)
        water_y = self.manager.settings.height - 120
        pygame.draw.rect(surface, (60, 150, 230), (0, water_y, 1024, 120))
        pygame.draw.line(surface, (40, 40, 40), (0, water_y), (1024, water_y), 4) # shore line

        # Draw wave scrolling lines
        for offset in [-128, 0, 128, 256, 384, 512, 640, 768, 896, 1024]:
            x = (offset - self.water_scroll) % 1152 - 128
            pygame.draw.arc(surface, (110, 190, 255), (x, water_y + 30, 80, 20), 3.14, 0, 3)
            pygame.draw.arc(surface, (110, 190, 255), (x + 64, water_y + 70, 80, 20), 3.14, 0, 3)

        # Draw clouds in sky/header
        self.draw_cloud(surface, self.cloud_x1, 60, 80, 40)
        self.draw_cloud(surface, self.cloud_x2, 100, 120, 50)

        # Title Card (Drop Shadow Text)
        title_text = self.tr("RIVER CROSSING")
        subtitle_text = self.tr("RESCUE MISSION")
        
        # Shadow
        ts = self.title_font.render(title_text, True, (40, 45, 50))
        surface.blit(ts, (self.manager.settings.width // 2 - ts.get_width() // 2, 84))
        # Main text
        tm = self.title_font.render(title_text, True, (255, 255, 255))
        surface.blit(tm, (self.manager.settings.width // 2 - tm.get_width() // 2, 80))

        # Subtitle Shadow
        ss = self.subtitle_font.render(subtitle_text, True, (40, 45, 50))
        surface.blit(ss, (self.manager.settings.width // 2 - ss.get_width() // 2 + 1, 146))
        # Subtitle Main (bright orange)
        sm = self.subtitle_font.render(subtitle_text, True, (255, 150, 0))
        surface.blit(sm, (self.manager.settings.width // 2 - sm.get_width() // 2, 144))

        # Draw Buttons
        for btn in self.buttons:
            btn.draw(surface, self.manager.settings.current_language)

        self.btn_lang.text = f"Language: {self.manager.settings.current_language}"
        self.btn_lang.draw(surface, self.manager.settings.current_language)

    def draw_cloud(self, surface, x, y, width, height):
        # Cartoon cloud shape using overlapping white ellipses
        pygame.draw.ellipse(surface, (255, 255, 255), (x, y, width, height))
        pygame.draw.ellipse(surface, (255, 255, 255), (x + width * 0.2, y - height * 0.3, width * 0.6, height * 0.8))
        pygame.draw.ellipse(surface, (255, 255, 255), (x + width * 0.4, y, width * 0.5, height * 0.9))


# ----------------------------------------------------
# INSTRUCTIONS SCENE
# ----------------------------------------------------
class InstructionsScene(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.btn_back = Button(50, 50, 120, 40, "Back", self.back_to_menu)
        self.font_title = pygame.font.Font(None, 40)
        self.font_text = pygame.font.Font(None, 24)

    def back_to_menu(self):
        self.manager.change_scene(MainMenuScene(self.manager))

    def handle_event(self, event):
        self.btn_back.handle_event(event, self.manager.audio_mgr)

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((240, 240, 235))
        
        # Back button
        self.btn_back.draw(surface, self.manager.settings.current_language)

        # Header Title
        title_surf = self.font_title.render(self.tr("Rescue Instructions"), True, (40, 40, 40))
        surface.blit(title_surf, (self.manager.settings.width // 2 - title_surf.get_width() // 2, 55))

        # Box border
        content_rect = pygame.Rect(100, 130, 824, 530)
        pygame.draw.rect(surface, (255, 255, 255), content_rect, border_radius=12)
        pygame.draw.rect(surface, (40, 40, 40), content_rect, width=3, border_radius=12)

        # Instructions text
        text = (
            "Welcome to the River Crossing Rescue Mission! As a Rescue Worker, your objective "
            "is to transport stranded survivors, animals, and emergency kits from the Left Bank "
            "to the Right Bank.\n\n"
            "EXPLORATION PHASE:\n"
            "- Move around the map using WASD or the ARROW KEYS.\n"
            "- Talk to characters on the shore by walking near them.\n"
            "- To trigger a crossing operation, walk up to the RAFT DOCK / CONTROL PANEL on "
            "the water's edge and press SPACE or E.\n\n"
            "PUZZLE CROSSING PHASE:\n"
            "- An interactive crossing interface will overlay the screen.\n"
            "- Click on characters on the current bank to LOAD them onto the raft.\n"
            "- Click on characters on the raft to UNLOAD them back to the bank.\n"
            "- Click CROSS RIVER to send the raft to the other side.\n"
            "- If your bank state violates safety guidelines (e.g. Dog left with Goat, or Survivors "
            "outnumbering Workers), the mission fails and the puzzle resets!\n"
            "- Solve the puzzle to return to the map. Then walk to the RESCUE TENT (exit) on the "
            "Right Bank to secure victory!"
        )

        lines = wrap_text(self.tr(text), self.font_text, 784)
        y_pos = 160
        for line in lines:
            line_surf = self.font_text.render(line, True, (50, 50, 50))
            surface.blit(line_surf, (125, y_pos))
            y_pos += 24


# ----------------------------------------------------
# SETTINGS SCENE
# ----------------------------------------------------
class SettingsScene(Scene):
    def __init__(self, manager, parent_scene):
        super().__init__(manager)
        self.parent_scene = parent_scene
        
        # Center coordinates
        w = self.manager.settings.width
        cx = w // 2
        
        self.btn_back = Button(50, 50, 120, 40, "Back", self.back)
        self.font_title = pygame.font.Font(None, 40)
        
        # Sliders and toggles
        self.slider_master = Slider(cx - 150, 220, 300, 12, "Master Volume", 0.0, 1.0, self.manager.settings.master_volume, self.set_master)
        self.slider_music = Slider(cx - 150, 300, 300, 12, "Music Volume", 0.0, 1.0, self.manager.settings.music_volume, self.set_music)
        self.slider_sfx = Slider(cx - 150, 380, 300, 12, "SFX Volume", 0.0, 1.0, self.manager.settings.sfx_volume, self.set_sfx)
        
        self.toggle_fullscreen = Toggle(cx + 80, 470, 60, 24, "Fullscreen Mode", self.manager.settings.fullscreen, self.set_fullscreen)

    def back(self):
        # Save and return
        self.manager.settings.save()
        self.manager.change_scene(self.parent_scene)

    def set_master(self, val):
        self.manager.settings.master_volume = val
        self.manager.audio_mgr.update_volumes()

    def set_music(self, val):
        self.manager.settings.music_volume = val
        self.manager.audio_mgr.update_volumes()

    def set_sfx(self, val):
        self.manager.settings.sfx_volume = val
        self.manager.audio_mgr.update_volumes()

    def set_fullscreen(self, val):
        self.manager.settings.fullscreen = val
        # Apply screen change
        if val:
            pygame.display.set_mode((self.manager.settings.width, self.manager.settings.height), pygame.FULLSCREEN)
        else:
            pygame.display.set_mode((self.manager.settings.width, self.manager.settings.height))

    def handle_event(self, event):
        self.btn_back.handle_event(event, self.manager.audio_mgr)
        self.slider_master.handle_event(event)
        self.slider_music.handle_event(event)
        self.slider_sfx.handle_event(event)
        self.toggle_fullscreen.handle_event(event, self.manager.audio_mgr)

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((240, 240, 235))
        
        self.btn_back.draw(surface, self.manager.settings.current_language)
        
        # Title
        title_surf = self.font_title.render(self.tr("Settings Menu"), True, (40, 40, 40))
        surface.blit(title_surf, (self.manager.settings.width // 2 - title_surf.get_width() // 2, 55))
        
        # Settings box background
        content_rect = pygame.Rect(200, 140, 624, 460)
        pygame.draw.rect(surface, (255, 255, 255), content_rect, border_radius=12)
        pygame.draw.rect(surface, (40, 40, 40), content_rect, width=3, border_radius=12)
        
        # Render sliders & toggles
        self.slider_master.draw(surface, self.manager.settings.current_language)
        self.slider_music.draw(surface, self.manager.settings.current_language)
        self.slider_sfx.draw(surface, self.manager.settings.current_language)
        self.toggle_fullscreen.draw(surface, self.manager.settings.current_language)


# ----------------------------------------------------
# CREDITS SCENE
# ----------------------------------------------------
class CreditsScene(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.btn_back = Button(50, 50, 120, 40, "Back", self.back_to_menu)
        self.font_title = pygame.font.Font(None, 40)
        self.font_text = pygame.font.Font(None, 24)

    def back_to_menu(self):
        self.manager.change_scene(MainMenuScene(self.manager))

    def handle_event(self, event):
        self.btn_back.handle_event(event, self.manager.audio_mgr)

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((240, 240, 235))
        self.btn_back.draw(surface, self.manager.settings.current_language)

        title_surf = self.font_title.render(self.tr("Mission Credits"), True, (40, 40, 40))
        surface.blit(title_surf, (self.manager.settings.width // 2 - title_surf.get_width() // 2, 55))

        # Box border
        content_rect = pygame.Rect(250, 180, 524, 380)
        pygame.draw.rect(surface, (255, 255, 255), content_rect, border_radius=12)
        pygame.draw.rect(surface, (40, 40, 40), content_rect, width=3, border_radius=12)

        credits_lines = [
            self.tr("RIVER CROSSING: RESCUE MISSION"),
            "",
            self.tr("GIVING A BIG APPLAUSE FOR MADAM ASIAH"),
            self.tr("Teach me lots about Python!"),
            "",
            self.tr("From SARAH NAYLI"),
            self.tr("Thank you madam for all words of wisdom"),
            self.tr("This is the exiting language ever"),
            "",
            self.tr("extra mark cikit madammmm"),
            self.tr("pecah otak dah saya nak cari coding perfect untuk game ni"),
            "",
            self.tr("Thank you for playing! <3")
        ]

        y_pos = 210
        for line in credits_lines:
            color = (220, 30, 30) if "RIVER" in line or "Rescue Workers" in line else (50, 50, 50)
            font_to_use = pygame.font.Font(None, 26) if line == credits_lines[0] else self.font_text
            
            line_surf = font_to_use.render(line, True, color)
            surface.blit(line_surf, (self.manager.settings.width // 2 - line_surf.get_width() // 2, y_pos))
            y_pos += 24


# ----------------------------------------------------
# LEVEL EXPLANATION SCENE (Dialogue popup before gameplay)
# ----------------------------------------------------
class LevelExplanationScene(Scene):
    def __init__(self, manager, level_idx):
        super().__init__(manager)
        self.level_idx = level_idx
        self.level_data = LevelData(level_idx)
        
        w = self.manager.settings.width
        h = self.manager.settings.height
        
        self.popup = DialoguePopup(150, 100, 724, 480, self.level_data.dialogue_intro, f"Rescue Dispatch: Mission {level_idx + 1}")
        
        self.btn_start = Button((w - 240) // 2, 600, 240, 48, "Deploy to Shore", self.start_rescue, color=(255, 100, 0), hover_color=(255, 130, 30))

    def start_rescue(self):
        self.manager.change_scene(GameplayScene(self.manager, self.level_idx))

    def handle_event(self, event):
        self.btn_start.handle_event(event, self.manager.audio_mgr)

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((110, 200, 90)) # Draw background green landscape
        
        # Tiled river band in background
        pygame.draw.rect(surface, (60, 150, 230), (0, 400, 1024, 368))
        pygame.draw.line(surface, (40, 40, 40), (0, 400), (1024, 400), 4)

        self.popup.draw(surface, self.manager.settings.current_language)
        self.btn_start.draw(surface, self.manager.settings.current_language)


# ----------------------------------------------------
# GAMEPLAY SCENE (Walk around and interact)
# ----------------------------------------------------
class GameplayScene(Scene):
    def __init__(self, manager, level_idx):
        super().__init__(manager)
        self.level_idx = level_idx
        self.level_data = LevelData(level_idx)
        self.puzzle_solved = False
        
        # Load tiles
        images_dir = "assets/images"
        self.tile_imgs = {
            0: pygame.image.load(os.path.join(images_dir, "tile_grass.png")),
            1: pygame.image.load(os.path.join(images_dir, "tile_water.png")),
            2: pygame.image.load(os.path.join(images_dir, "tile_rock.png")),
            3: pygame.image.load(os.path.join(images_dir, "tile_tree.png")),
            4: pygame.image.load(os.path.join(images_dir, "tile_dirt.png")),
            5: pygame.image.load(os.path.join(images_dir, "tile_exit.png"))
        }
        
        # Load Raft in-world sprite
        self.raft_img = pygame.image.load(os.path.join(images_dir, "raft.png"))
        
        # Init player
        self.player = Player(self.level_data.player_start_pos[0], self.level_data.player_start_pos[1], os.path.join(images_dir, "player.png"))
        
        # Load NPC textures
        self.npc_sprites = {}
        for npc_info in self.level_data.npcs:
            self.npc_sprites[npc_info["name"]] = pygame.image.load(os.path.join(images_dir, npc_info["image_name"]))
            
        # UI overlays
        self.show_pause = False
        self.show_settings = False
        self.show_hint = False
        
        # HUD Buttons
        self.hud_buttons = [
            Button(880, 10, 120, 36, "Pause (Esc)", self.toggle_pause, font_size=18),
            Button(880, 52, 120, 36, "Restart", self.restart_level, font_size=18, color=(200, 100, 30), hover_color=(220, 120, 40)),
            Button(880, 94, 120, 36, "Hint", self.toggle_hint, font_size=18, color=(100, 180, 100), hover_color=(120, 200, 120)),
            Button(880, 136, 120, 36, f"Language: {self.manager.settings.current_language}", self.toggle_language, font_size=18, color=(50, 50, 50), hover_color=(70, 70, 70))
        ]
        
        # Pause Overlay buttons
        pw, ph = 260, 48
        px = (self.manager.settings.width - pw) // 2
        py = 220
        self.pause_buttons = [
            Button(px, py, pw, ph, "Resume Mission", self.toggle_pause, color=(255, 100, 0), hover_color=(255, 130, 30)),
            Button(px, py + 60, pw, ph, "Restart Level", self.restart_level),
            Button(px, py + 120, pw, ph, "Settings Menu", self.open_settings),
            Button(px, py + 180, pw, ph, "Main Menu", self.exit_to_main),
            Button(px, py + 240, pw, ph, "Quit Game", self.quit_game, color=(200, 50, 50), hover_color=(230, 70, 70))
        ]
        
        # In-game state
        self.timer = 0.0
        self.moves_counter = 0
        self.hud_font = pygame.font.Font(None, 24)
        
        self.manager.audio_mgr.play_music("game")
        
        # Dialogues
        self.active_dialogue = None
        
        # Hint dialog
        self.hint_popup = DialoguePopup(250, 200, 524, 250, self.level_data.hint_text, "Rescue Hint")

    def toggle_pause(self):
        self.show_pause = not self.show_pause
        self.show_settings = False
        self.show_hint = False

    def restart_level(self):
        self.manager.change_scene(GameplayScene(self.manager, self.level_idx), fade=True)

    def toggle_hint(self):
        self.show_hint = not self.show_hint
        self.show_pause = False

    def toggle_language(self):
        settings = self.manager.settings
        settings.current_language = 'MS' if settings.current_language == 'EN' else 'EN'
        settings.save()

    def open_settings(self):
        self.show_settings = True
        # Setup settings sub-controls inside gameplay overlay
        cx = self.manager.settings.width // 2
        self.gameplay_settings_controls = [
            Slider(cx - 150, 250, 300, 12, "Master Volume", 0.0, 1.0, self.manager.settings.master_volume, self.set_master),
            Slider(cx - 150, 330, 300, 12, "Music Volume", 0.0, 1.0, self.manager.settings.music_volume, self.set_music),
            Slider(cx - 150, 410, 300, 12, "SFX Volume", 0.0, 1.0, self.manager.settings.sfx_volume, self.set_sfx),
            Toggle(cx + 80, 490, 60, 24, "Fullscreen Mode", self.manager.settings.fullscreen, self.set_fullscreen),
            Button(cx - 60, 550, 120, 38, "Close Settings", self.close_settings)
        ]

    def set_master(self, val):
        self.manager.settings.master_volume = val
        self.manager.audio_mgr.update_volumes()

    def set_music(self, val):
        self.manager.settings.music_volume = val
        self.manager.audio_mgr.update_volumes()

    def set_sfx(self, val):
        self.manager.settings.sfx_volume = val
        self.manager.audio_mgr.update_volumes()

    def set_fullscreen(self, val):
        self.manager.settings.fullscreen = val
        if val:
            pygame.display.set_mode((self.manager.settings.width, self.manager.settings.height), pygame.FULLSCREEN)
        else:
            pygame.display.set_mode((self.manager.settings.width, self.manager.settings.height))

    def close_settings(self):
        self.manager.settings.save()
        self.show_settings = False

    def exit_to_main(self):
        self.manager.settings.save()
        self.manager.change_scene(MainMenuScene(self.manager))

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def on_puzzle_solved(self, total_moves):
        self.puzzle_solved = True
        self.moves_counter = total_moves
        
        # Teleport player to the right dock
        self.player.x = float(self.level_data.right_dock_pos[0])
        self.player.y = float(self.level_data.right_dock_pos[1])
        self.player.rect.x = int(self.player.x)
        self.player.rect.y = int(self.player.y)
        
        # Start playing standard gameplay music again
        self.manager.audio_mgr.play_music("game")

    def handle_event(self, event):
        # Escape key pauses
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.toggle_pause()
            return

        if self.show_pause:
            if self.show_settings:
                for ctrl in self.gameplay_settings_controls:
                    if isinstance(ctrl, Button) or isinstance(ctrl, Toggle):
                        ctrl.handle_event(event, self.manager.audio_mgr)
                    else:
                        ctrl.handle_event(event)
            else:
                for btn in self.pause_buttons:
                    btn.handle_event(event, self.manager.audio_mgr)
            return

        if self.show_hint:
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                self.show_hint = False
            return

        if self.active_dialogue:
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                self.active_dialogue = None
            return

        # HUD button clicks
        for btn in self.hud_buttons:
            if btn.handle_event(event, self.manager.audio_mgr):
                return

        # Map Interaction: check near raft trigger
        if event.type == pygame.KEYDOWN and (event.key == pygame.K_SPACE or event.key == pygame.K_e):
            if not self.puzzle_solved:
                # Check player distance to raft trigger dock
                trigger_rect = pygame.Rect(self.level_data.raft_trigger_rect)
                if self.player.rect.colliderect(trigger_rect.inflate(20, 20)):
                    # Open Puzzle Overlay Scene
                    self.manager.change_scene(PuzzleScene(self.manager, self.level_idx, self))
                    return

            # Check talking to NPCs
            if not self.puzzle_solved:
                for npc_info in self.level_data.npcs:
                    npc_rect = pygame.Rect(npc_info["grid_pos"][0] * 48, npc_info["grid_pos"][1] * 48, 48, 48)
                    if self.player.rect.colliderect(npc_rect.inflate(24, 24)):
                        # Show dialogue hint
                        self.manager.audio_mgr.play_sfx("hover")
                        hint_clean = self.tr(self.level_data.hint_text).replace(self.tr("Hint: "), "")
                        dialogue_body = f"{self.tr('I need to get across. Talk to the dock panel to coordinate loading. Remember:')} {hint_clean}"
                        self.active_dialogue = DialoguePopup(250, 200, 524, 250, 
                            dialogue_body, 
                            npc_info["display_name"]) # DialoguePopup translates title and body
                        return

    def update(self, dt):
        if self.show_pause or self.show_hint or self.active_dialogue:
            return # Paused

        self.timer += dt

        # Player movements
        keys = pygame.key.get_pressed()
        dx, dy = self.player.handle_input(keys)
        self.player.update(dx, dy, self.level_data.obstacles, self.manager.audio_mgr)

        # Check Exit condition
        exit_tile_rect = pygame.Rect(self.level_data.exit_pos[0] * 48, self.level_data.exit_pos[1] * 48, 48, 48)
        if self.player.rect.colliderect(exit_tile_rect):
            if self.puzzle_solved:
                # Level Complete! Transition to victory scene
                self.manager.audio_mgr.stop_music()
                self.manager.audio_mgr.play_sfx("success")
                self.manager.change_scene(VictoryScene(self.manager, self.level_idx, self.moves_counter, self.timer))
            else:
                # Show dialogue reminder that puzzle isn't solved
                self.active_dialogue = DialoguePopup(250, 200, 524, 250, 
                    "You cannot access the rescue helicopter yet. You must first transport all stranded people and materials safely to this side using the raft!", 
                    "Rescue Command")

    def draw(self, surface):
        # 1. Draw Map Tiles
        for r in range(self.level_data.rows):
            for c in range(self.level_data.cols):
                tile_val = self.level_data.grid[r][c]
                # If puzzle is solved, render exit tent open or just regular tent
                surface.blit(self.tile_imgs[tile_val], (c * 48, r * 48))

        # 2. Draw Raft docked
        if not self.puzzle_solved:
            # Raft on the left bank dock
            surface.blit(self.raft_img, (6 * 48, 7 * 48))
        else:
            # Raft on the right bank dock
            surface.blit(self.raft_img, (11 * 48, 7 * 48))

        # 3. Draw NPCs
        if not self.puzzle_solved:
            # Render NPCs on Left bank starting grid coordinates
            for npc_info in self.level_data.npcs:
                nx = npc_info["grid_pos"][0] * 48
                ny = npc_info["grid_pos"][1] * 48
                surface.blit(self.npc_sprites[npc_info["name"]], (nx, ny))
        else:
            # Render NPCs gathered near the right bank dock (standing around path grid columns 13-14)
            for idx, npc_info in enumerate(self.level_data.npcs):
                # Cluster them dynamically
                nx = (13 + (idx % 2)) * 48
                ny = (6 + (idx // 2) * 2) * 48
                surface.blit(self.npc_sprites[npc_info["name"]], (nx, ny))

        # 4. Draw Player
        self.player.draw(surface)

        # 5. Draw interactive prompt "Press SPACE to start crossing"
        if not self.puzzle_solved:
            trigger_rect = pygame.Rect(self.level_data.raft_trigger_rect)
            if self.player.rect.colliderect(trigger_rect.inflate(20, 20)):
                # Display prompt card
                prompt_surf = self.hud_font.render(self.tr("Press SPACE / E to use raft control panel"), True, (255, 255, 255))
                # Shadow
                prompt_shadow = self.hud_font.render(self.tr("Press SPACE / E to use raft control panel"), True, (30, 30, 30))
                
                px = (self.manager.settings.width - prompt_surf.get_width()) // 2
                py = 680
                
                # Render background capsule
                pygame.draw.rect(surface, (40, 45, 50), (px - 10, py - 4, prompt_surf.get_width() + 20, 28), border_radius=5)
                pygame.draw.rect(surface, (255, 100, 0), (px - 10, py - 6, prompt_surf.get_width() + 20, 28), border_radius=5, width=2)
                
                surface.blit(prompt_shadow, (px + 1, py - 1))
                surface.blit(prompt_surf, (px, py - 2))

        # 6. Draw HUD overlay (Top bar)
        pygame.draw.rect(surface, (245, 245, 240), (0, 0, 860, 140), border_radius=10)
        pygame.draw.rect(surface, (40, 40, 40), (0, 0, 860, 140), width=3, border_radius=10)
        
        # Level text
        lvl_str = self.tr(f"CURRENT MISSION: Level {self.level_idx + 1}")
        lvl_surf = self.hud_font.render(lvl_str, True, (220, 30, 30))
        surface.blit(lvl_surf, (20, 15))
        
        # Objective text
        obj_str = self.tr(self.level_data.objective_text)
        obj_surf = self.hud_font.render(obj_str, True, (40, 40, 40))
        surface.blit(obj_surf, (20, 45))
        
        # Moves count
        moves_str = f"{self.tr('Raft Crossings')}: {self.moves_counter}"
        moves_surf = self.hud_font.render(moves_str, True, (40, 40, 40))
        surface.blit(moves_surf, (20, 75))

        # Timer
        mins = int(self.timer // 60)
        secs = int(self.timer % 60)
        time_str = f"{self.tr('Time Elapsed')}: {mins:02d}:{secs:02d}"
        time_surf = self.hud_font.render(time_str, True, (40, 40, 40))
        surface.blit(time_surf, (20, 105))

        # Render HUD buttons
        for btn in self.hud_buttons:
            if btn.callback == self.toggle_language:
                btn.text = f"Language: {self.manager.settings.current_language}"
            btn.draw(surface, self.manager.settings.current_language)

        # 7. Pause Menu Overlay
        if self.show_pause:
            # Dim background
            dim = pygame.Surface((self.manager.settings.width, self.manager.settings.height), pygame.SRCALPHA)
            dim.fill((0, 0, 0, 150))
            surface.blit(dim, (0, 0))

            if self.show_settings:
                # Draw settings card
                settings_rect = pygame.Rect(200, 140, 624, 480)
                pygame.draw.rect(surface, (255, 255, 255), settings_rect, border_radius=12)
                pygame.draw.rect(surface, (40, 40, 40), settings_rect, width=3, border_radius=12)
                
                # Title
                st_font = pygame.font.Font(None, 36)
                st_surf = st_font.render(self.tr("Mission Settings"), True, (40, 40, 40))
                surface.blit(st_surf, (self.manager.settings.width // 2 - st_surf.get_width() // 2, 170))

                for ctrl in self.gameplay_settings_controls:
                    ctrl.draw(surface, self.manager.settings.current_language)
            else:
                # Draw Pause Box Card
                pause_rect = pygame.Rect(300, 140, 424, 460)
                pygame.draw.rect(surface, (245, 245, 240), pause_rect, border_radius=12)
                pygame.draw.rect(surface, (40, 40, 40), pause_rect, width=4, border_radius=12)
                
                # Title
                p_font = pygame.font.Font(None, 36)
                p_surf = p_font.render(self.tr("Mission Paused"), True, (220, 30, 30))
                surface.blit(p_surf, (self.manager.settings.width // 2 - p_surf.get_width() // 2, 165))

                for btn in self.pause_buttons:
                    btn.draw(surface, self.manager.settings.current_language)

        # 8. Hint Overlay
        if self.show_hint:
            dim = pygame.Surface((self.manager.settings.width, self.manager.settings.height), pygame.SRCALPHA)
            dim.fill((0, 0, 0, 100))
            surface.blit(dim, (0, 0))
            self.hint_popup.draw(surface, self.manager.settings.current_language)

        # 9. Active NPC dialogue popups
        if self.active_dialogue:
            dim = pygame.Surface((self.manager.settings.width, self.manager.settings.height), pygame.SRCALPHA)
            dim.fill((0, 0, 0, 100))
            surface.blit(dim, (0, 0))
            self.active_dialogue.draw(surface, self.manager.settings.current_language)


# ----------------------------------------------------
# PUZZLE SCENE (Interactive overlay for raft crossing)
# ----------------------------------------------------
class PuzzleScene(Scene):
    def __init__(self, manager, level_idx, gameplay_scene):
        super().__init__(manager)
        self.level_idx = level_idx
        self.gameplay_scene = gameplay_scene
        
        # Init logical puzzle solver state
        self.puzzle = RaftPuzzle(level_idx)
        
        # Asset cache
        images_dir = "assets/images"
        self.tile_grass = pygame.image.load(os.path.join(images_dir, "tile_grass.png"))
        self.tile_water = pygame.image.load(os.path.join(images_dir, "tile_water.png"))
        self.raft_img = pygame.image.load(os.path.join(images_dir, "raft.png"))
        
        # Load entities images
        self.entity_sprites = {}
        # Make a combined list of all puzzle entities to cache their sprites
        all_entities = list(self.puzzle.left_bank)
        for ent in all_entities:
            self.entity_sprites[ent.name] = pygame.image.load(os.path.join(images_dir, ent.image_name))

        # Raft screen coordinates for animation
        # Left dock center: X=304. Right dock center: X=624.
        self.raft_x = 304.0
        self.raft_y = 336.0
        self.animating = False
        self.target_raft_x = 304.0
        self.raft_vx = 0.0
        
        # UI controls
        self.btn_cross = Button(412, 600, 200, 48, "CROSS RIVER", self.trigger_cross, color=(255, 100, 0), hover_color=(255, 130, 30))
        self.btn_exit = Button(30, 30, 120, 36, "Exit to Map", self.exit_to_map, font_size=18)
        self.btn_reset = Button(30, 80, 120, 36, "Reset", self.reset_puzzle, font_size=18, color=(200, 50, 50), hover_color=(230, 70, 70))
        self.btn_hint = Button(874, 30, 120, 36, "View Hint", self.show_hint, font_size=18, color=(100, 180, 100), hover_color=(120, 200, 120))
        self.btn_lang = Button(874, 80, 120, 36, f"Language: {self.manager.settings.current_language}", self.toggle_language, font_size=18, color=(50, 50, 50), hover_color=(70, 70, 70))

        # Dialogue popup states
        self.active_popup = None
        self.success_state = False
        self.hovered_entity = None
        
        self.font_ui = pygame.font.Font(None, 24)
        
        self.manager.audio_mgr.play_music("menu") # Play upbeat arpeggio for puzzle solving

    def exit_to_map(self):
        # Simply return back to gameplay scene
        self.manager.change_scene(self.gameplay_scene)

    def toggle_language(self):
        settings = self.manager.settings
        settings.current_language = 'MS' if settings.current_language == 'EN' else 'EN'
        settings.save()

    def reset_puzzle(self):
        self.puzzle.reset()
        self.raft_x = 304.0
        self.animating = False
        self.active_popup = None
        self.success_state = False

    def show_hint(self):
        self.active_popup = DialoguePopup(250, 200, 524, 250, self.puzzle.get_hint(), "Puzzle Hint")

    def trigger_cross(self):
        if self.animating or self.active_popup:
            return

        # Pre-validate if crossing is even allowed (e.g. at least 1 person steers)
        if self.level_idx in [0, 1]:
            has_rescuer = any(e.name == "rescuer" for e in self.puzzle.raft)
            if not has_rescuer:
                self.manager.audio_mgr.play_sfx("error")
                self.active_popup = DialoguePopup(250, 200, 524, 250, "The Rescuer must be on the raft to steer it!", "Safety Warning")
                return
        else:
            if len(self.puzzle.raft) == 0:
                self.manager.audio_mgr.play_sfx("error")
                self.active_popup = DialoguePopup(250, 200, 524, 250, "The raft must have at least one person on board to steer!", "Safety Warning")
                return

        # Start animation
        self.animating = True
        self.target_raft_x = 624.0 if self.puzzle.raft_pos == "left" else 304.0
        # 60 frames animation (approx 1 second)
        self.raft_vx = (self.target_raft_x - self.raft_x) / 60.0

    def handle_event(self, event):
        if self.animating:
            return

        if self.active_popup:
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                # If victory clicked, transition back to gameplay
                if self.success_state:
                    self.gameplay_scene.on_puzzle_solved(self.puzzle.moves)
                    self.manager.change_scene(self.gameplay_scene)
                else:
                    # If failure clicked, reset puzzle
                    self.reset_puzzle()
                self.active_popup = None
            return

        # Handle UI Button inputs
        if self.btn_cross.handle_event(event, self.manager.audio_mgr):
            return
        if self.btn_exit.handle_event(event, self.manager.audio_mgr):
            return
        if self.btn_reset.handle_event(event, self.manager.audio_mgr):
            return
        if self.btn_hint.handle_event(event, self.manager.audio_mgr):
            return
        if self.btn_lang.handle_event(event, self.manager.audio_mgr):
            return

        # Handle character click loaders
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos
            # Generate click collision rects
            click_targets = self.get_entity_clickable_rects()
            for ent, rect in click_targets.items():
                if rect.collidepoint(mouse_pos):
                    # Play short click sound
                    self.manager.audio_mgr.play_sfx("hover")
                    # Determine where the entity is currently: Bank or Raft
                    if ent in self.puzzle.raft:
                        # Try to unload it
                        self.puzzle.unload_from_raft(ent)
                    else:
                        # Try to load it
                        current_bank = self.puzzle.left_bank if self.puzzle.raft_pos == "left" else self.puzzle.right_bank
                        if ent in current_bank:
                            if len(self.puzzle.raft) >= self.puzzle.get_max_raft_capacity():
                                self.manager.audio_mgr.play_sfx("error")
                                self.active_popup = DialoguePopup(250, 200, 524, 200, "The raft is full! It can only carry up to 2 items/people.", "Capacity Warning")
                            else:
                                self.puzzle.load_to_raft(ent)
                    break

    def update(self, dt):
        if self.animating:
            self.raft_x += self.raft_vx * (60.0 * dt)
            # Check finished
            if (self.raft_vx > 0 and self.raft_x >= self.target_raft_x) or (self.raft_vx < 0 and self.raft_x <= self.target_raft_x):
                self.raft_x = self.target_raft_x
                self.animating = False
                
                # Actually process logic change inside puzzle
                is_safe, reason = self.puzzle.cross()
                if not is_safe:
                    self.manager.audio_mgr.play_sfx("error")
                    self.active_popup = DialoguePopup(250, 200, 524, 250, reason, "Incident Report")
                    self.success_state = False
                else:
                    # Check if puzzle is solved
                    if self.puzzle.is_solved():
                        self.manager.audio_mgr.play_sfx("success")
                        self.active_popup = DialoguePopup(250, 200, 524, 250, 
                            "Mission Successful! All cargo and team members have been safely transported "
                            "across the river.\n\nClick anywhere to return to the rescue site.", "Mission Complete")
                        self.success_state = True

        # Check hovers for custom outline display
        mouse_pos = pygame.mouse.get_pos()
        self.hovered_entity = None
        if not self.animating and not self.active_popup:
            rects = self.get_entity_clickable_rects()
            for ent, rect in rects.items():
                if rect.collidepoint(mouse_pos):
                    self.hovered_entity = ent
                    break

    def get_entity_clickable_rects(self):
        # Maps entities to screen Rects
        rects = {}
        
        # Left Bank characters
        for idx, ent in enumerate(self.puzzle.left_bank):
            rx = 60 + idx * 75
            ry = 360
            rects[ent] = pygame.Rect(rx, ry, 48, 48)

        # Right Bank characters
        for idx, ent in enumerate(self.puzzle.right_bank):
            rx = 684 + idx * 75
            ry = 360
            rects[ent] = pygame.Rect(rx, ry, 48, 48)

        # Raft characters
        for idx, ent in enumerate(self.puzzle.raft):
            rx = int(self.raft_x) + 12 + idx * 40
            ry = int(self.raft_y) + 24
            rects[ent] = pygame.Rect(rx, ry, 48, 48)
            
        return rects

    def draw(self, surface):
        # Draw background tiled banks and river
        # Left Bank grass: cols 0 to 7 (width 384)
        for r in range(16):
            for c in range(8):
                surface.blit(self.tile_grass, (c * 48, r * 48))
                
        # River water: cols 8 to 12 (width 240)
        for r in range(16):
            for c in range(8, 13):
                surface.blit(self.tile_water, (c * 48, r * 48))
                
        # Right Bank grass: cols 13 to 20 (width 384)
        for r in range(16):
            for c in range(13, 21):
                surface.blit(self.tile_grass, (c * 48, r * 48))

        # Draw cute dock piers
        pygame.draw.rect(surface, (100, 70, 40), (336, 336, 48, 96), border_radius=4)
        pygame.draw.rect(surface, (40, 40, 40), (336, 336, 48, 96), width=2, border_radius=4)
        pygame.draw.rect(surface, (100, 70, 40), (624, 336, 48, 96), border_radius=4)
        pygame.draw.rect(surface, (40, 40, 40), (624, 336, 48, 96), width=2, border_radius=4)

        # Draw the Raft image
        surface.blit(self.raft_img, (int(self.raft_x), int(self.raft_y)))

        # Draw character sprites
        rects = self.get_entity_clickable_rects()
        for ent, rect in rects.items():
            sprite = self.entity_sprites[ent.name]
            surface.blit(sprite, rect.topleft)
            
            # Hover highlight
            if ent == self.hovered_entity:
                pygame.draw.rect(surface, (255, 255, 255), rect.inflate(4, 4), width=2, border_radius=6)
                
            # Draw tiny name label below sprite
            name_surf = self.font_ui.render(self.tr(ent.display_name), True, (40, 40, 40))
            # Text background bubble
            bubble_rect = pygame.Rect(rect.centerx - name_surf.get_width() // 2 - 4, rect.bottom + 6, name_surf.get_width() + 8, 16)
            pygame.draw.rect(surface, (245, 245, 240), bubble_rect, border_radius=3)
            pygame.draw.rect(surface, (40, 40, 40), bubble_rect, width=1, border_radius=3)
            surface.blit(name_surf, (rect.centerx - name_surf.get_width() // 2, rect.bottom + 7))

        # Top dashboard panel overlay
        pygame.draw.rect(surface, (245, 245, 240), (200, 15, 624, 80), border_radius=8)
        pygame.draw.rect(surface, (40, 40, 40), (200, 15, 624, 80), width=2, border_radius=8)
        
        # Display puzzle level title & moves
        p_title = f"{self.tr('Raft Crossings')}: {self.puzzle.moves} | {self.tr('Current Bank')}: {self.tr(self.puzzle.raft_pos.upper())}"
        p_surf = self.font_ui.render(p_title, True, (220, 30, 30))
        surface.blit(p_surf, (512 - p_surf.get_width() // 2, 28))
        
        objective = "Rescue Target: Get all team members and items to the Right Bank safely."
        obj_surf = self.font_ui.render(self.tr(objective), True, (50, 50, 50))
        surface.blit(obj_surf, (512 - obj_surf.get_width() // 2, 56))

        # Draw control buttons
        self.btn_cross.draw(surface, self.manager.settings.current_language)
        self.btn_exit.draw(surface, self.manager.settings.current_language)
        self.btn_reset.draw(surface, self.manager.settings.current_language)
        self.btn_hint.draw(surface, self.manager.settings.current_language)
        self.btn_lang.text = f"Language: {self.manager.settings.current_language}"
        self.btn_lang.draw(surface, self.manager.settings.current_language)

        # Draw overlays
        if self.active_popup:
            # Dim
            dim = pygame.Surface((self.manager.settings.width, self.manager.settings.height), pygame.SRCALPHA)
            dim.fill((0, 0, 0, 100))
            surface.blit(dim, (0, 0))
            self.active_popup.draw(surface, self.manager.settings.current_language)


# ----------------------------------------------------
# VICTORY SCENE
# ----------------------------------------------------
class VictoryScene(Scene):
    def __init__(self, manager, level_idx, crossings_used, time_taken):
        super().__init__(manager)
        self.level_idx = level_idx
        self.crossings_used = crossings_used
        self.time_taken = time_taken
        
        self.manager.audio_mgr.play_music("victory", loop=False)

        w = self.manager.settings.width
        cx = w // 2
        
        self.font_title = pygame.font.Font(None, 48)
        self.font_stats = pygame.font.Font(None, 28)

        # Buttons
        btn_w, btn_h = 240, 48
        # Determine if there's a next level
        if self.level_idx < 2:
            self.btn_next = Button(cx - btn_w // 2, 450, btn_w, btn_h, "Next Level", self.next_level, color=(255, 100, 0), hover_color=(255, 130, 30))
        else:
            self.btn_next = Button(cx - btn_w // 2, 450, btn_w, btn_h, "Play Again (Level 1)", self.restart_campaign, color=(255, 100, 0), hover_color=(255, 130, 30))

        self.btn_menu = Button(cx - btn_w // 2, 515, btn_w, btn_h, "Main Menu", self.back_to_menu)
        self.btn_exit = Button(cx - btn_w // 2, 580, btn_w, btn_h, "Exit Game", self.quit_game, color=(200, 50, 50), hover_color=(230, 70, 70))

    def next_level(self):
        self.manager.change_scene(LevelExplanationScene(self.manager, self.level_idx + 1))

    def restart_campaign(self):
        self.manager.change_scene(LevelExplanationScene(self.manager, 0))

    def back_to_menu(self):
        self.manager.change_scene(MainMenuScene(self.manager))

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def handle_event(self, event):
        self.btn_next.handle_event(event, self.manager.audio_mgr)
        self.btn_menu.handle_event(event, self.manager.audio_mgr)
        self.btn_exit.handle_event(event, self.manager.audio_mgr)

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((110, 200, 90)) # Green celebratory background

        # Draw a beautiful banner box
        cx = self.manager.settings.width // 2
        card_rect = pygame.Rect(cx - 250, 100, 500, 310)
        pygame.draw.rect(surface, (245, 245, 240), card_rect, border_radius=15)
        pygame.draw.rect(surface, (40, 40, 40), card_rect, width=4, border_radius=15)

        # Title Text
        title_str = self.tr("RESCUE MISSION SUCCESS!") if self.level_idx == 2 else self.tr(f"MISSION {self.level_idx + 1} COMPLETE!")
        title_surf = self.font_title.render(title_str, True, (220, 30, 30))
        surface.blit(title_surf, (cx - title_surf.get_width() // 2, 130))

        # Sub-title congratulatory text
        sub_str = self.tr("You evacuated everyone safely!") if self.level_idx == 2 else self.tr("All targets safely crossed the river!")
        sub_surf = self.font_stats.render(sub_str, True, (50, 50, 50))
        surface.blit(sub_surf, (cx - sub_surf.get_width() // 2, 185))

        # Divider line
        pygame.draw.line(surface, (40, 40, 40), (cx - 200, 215), (cx + 200, 215), 2)

        # Stats
        moves_surf = self.font_stats.render(f"{self.tr('Raft Crossings Used')}: {self.crossings_used}", True, (40, 40, 40))
        surface.blit(moves_surf, (cx - moves_surf.get_width() // 2, 240))

        mins = int(self.time_taken // 60)
        secs = int(self.time_taken % 60)
        time_surf = self.font_stats.render(f"{self.tr('Time Taken')}: {mins:02d}:{secs:02d}", True, (40, 40, 40))
        surface.blit(time_surf, (cx - time_surf.get_width() // 2, 280))

        # Final congrats
        if self.level_idx == 2:
            congrats_surf = self.font_stats.render(self.tr("Congratulations, Campaign Completed!"), True, (255, 100, 0))
            surface.blit(congrats_surf, (cx - congrats_surf.get_width() // 2, 335))
        else:
            congrats_surf = self.font_stats.render(self.tr("Ready for the next deployment?"), True, (100, 150, 50))
            surface.blit(congrats_surf, (cx - congrats_surf.get_width() // 2, 335))

        # Draw Buttons
        self.btn_next.draw(surface, self.manager.settings.current_language)
        self.btn_menu.draw(surface, self.manager.settings.current_language)
        self.btn_exit.draw(surface, self.manager.settings.current_language)
