import os
import pygame

class GraphicsSynth:
    @staticmethod
    def generate_all_assets(images_dir):
        if not os.path.exists(images_dir):
            os.makedirs(images_dir)

        # Assets mapping
        assets = {
            "player.png": lambda: GraphicsSynth.draw_player(),
            "dog.png": lambda: GraphicsSynth.draw_dog(),
            "goat.png": lambda: GraphicsSynth.draw_goat(),
            "cabbage.png": lambda: GraphicsSynth.draw_cabbage(),
            "bear.png": lambda: GraphicsSynth.draw_bear(),
            "hiker.png": lambda: GraphicsSynth.draw_hiker(),
            "food.png": lambda: GraphicsSynth.draw_food(),
            "medic.png": lambda: GraphicsSynth.draw_medic(),
            "civilian.png": lambda: GraphicsSynth.draw_civilian(),
            "raft.png": lambda: GraphicsSynth.draw_raft(),
            "tile_grass.png": lambda: GraphicsSynth.draw_tile_grass(),
            "tile_water.png": lambda: GraphicsSynth.draw_tile_water(),
            "tile_rock.png": lambda: GraphicsSynth.draw_tile_rock(),
            "tile_tree.png": lambda: GraphicsSynth.draw_tile_tree(),
            "tile_dirt.png": lambda: GraphicsSynth.draw_tile_dirt(),
            "tile_exit.png": lambda: GraphicsSynth.draw_tile_exit()
        }

        for filename, drawer in assets.items():
            filepath = os.path.join(images_dir, filename)
            if not os.path.exists(filepath):
                print(f"Generating image asset: {filename}...")
                surf = drawer()
                pygame.image.save(surf, filepath)

    @staticmethod
    def draw_player():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Body (Blue uniform)
        pygame.draw.ellipse(surf, (30, 80, 200), (8, 16, 32, 28))
        # Orange Safety Vest
        pygame.draw.rect(surf, (255, 100, 0), (10, 20, 28, 16))
        pygame.draw.rect(surf, (255, 230, 0), (14, 20, 4, 16)) # Yellow reflect stripe
        pygame.draw.rect(surf, (255, 230, 0), (30, 20, 4, 16))
        # Head (Peach skin)
        pygame.draw.circle(surf, (245, 200, 170), (24, 15), 9)
        # Eyes
        pygame.draw.circle(surf, (0, 0, 0), (21, 14), 2)
        pygame.draw.circle(surf, (0, 0, 0), (27, 14), 2)
        # Smile
        pygame.draw.arc(surf, (0, 0, 0), (20, 15, 8, 6), 3.14, 0, 2)
        # Helmet (White)
        pygame.draw.ellipse(surf, (240, 240, 240), (13, 4, 22, 11))
        pygame.draw.rect(surf, (240, 240, 240), (13, 9, 22, 3))
        # Boots (Black)
        pygame.draw.rect(surf, (20, 20, 20), (12, 42, 9, 6), border_radius=2)
        pygame.draw.rect(surf, (20, 20, 20), (27, 42, 9, 6), border_radius=2)
        return surf

    @staticmethod
    def draw_dog():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Tail (Brown)
        pygame.draw.ellipse(surf, (160, 110, 60), (2, 22, 10, 6))
        # Legs (Brown)
        pygame.draw.rect(surf, (160, 110, 60), (12, 32, 6, 12))
        pygame.draw.rect(surf, (160, 110, 60), (26, 32, 6, 12))
        # Body (Brown)
        pygame.draw.ellipse(surf, (180, 120, 70), (8, 16, 30, 20))
        # Red Rescue Vest
        pygame.draw.ellipse(surf, (220, 30, 30), (14, 17, 16, 18))
        pygame.draw.rect(surf, (255, 255, 255), (20, 21, 4, 10)) # White cross
        pygame.draw.rect(surf, (255, 255, 255), (17, 24, 10, 4))
        # Head (Brown)
        pygame.draw.circle(surf, (180, 120, 70), (34, 18), 9)
        # Muzzle (Light brown)
        pygame.draw.ellipse(surf, (210, 150, 100), (32, 18, 12, 8))
        pygame.draw.circle(surf, (0, 0, 0), (41, 20), 2) # Nose
        # Eyes
        pygame.draw.circle(surf, (0, 0, 0), (32, 15), 2)
        # Ear (Dark brown)
        pygame.draw.ellipse(surf, (130, 80, 40), (29, 10, 6, 12))
        return surf

    @staticmethod
    def draw_goat():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Legs (Light grey)
        pygame.draw.rect(surf, (180, 180, 180), (12, 32, 5, 12))
        pygame.draw.rect(surf, (180, 180, 180), (28, 32, 5, 12))
        # Body (White/Cream)
        pygame.draw.ellipse(surf, (245, 245, 240), (8, 16, 28, 18))
        # Head (Cream)
        pygame.draw.ellipse(surf, (245, 245, 240), (28, 10, 12, 16))
        # Beard
        pygame.draw.polygon(surf, (230, 230, 220), [(32, 26), (36, 32), (30, 29)])
        # Horns (Grey)
        pygame.draw.arc(surf, (120, 120, 120), (22, 2, 12, 12), 0.1, 2.5, 3)
        pygame.draw.arc(surf, (120, 120, 120), (26, 2, 12, 12), 0.1, 2.5, 3)
        # Eyes
        pygame.draw.circle(surf, (0, 0, 0), (34, 15), 2)
        # Ears (Droopy)
        pygame.draw.ellipse(surf, (230, 220, 210), (25, 14, 5, 9))
        return surf

    @staticmethod
    def draw_cabbage():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Wooden Box
        pygame.draw.rect(surf, (139, 90, 43), (4, 12, 40, 32), border_radius=3)
        # Box stripes
        pygame.draw.line(surf, (90, 50, 20), (4, 22), (44, 22), 2)
        pygame.draw.line(surf, (90, 50, 20), (4, 32), (44, 32), 2)
        # Box corner brackets (Metallic grey)
        pygame.draw.rect(surf, (80, 80, 80), (4, 12, 6, 6))
        pygame.draw.rect(surf, (80, 80, 80), (38, 12, 6, 6))
        pygame.draw.rect(surf, (80, 80, 80), (4, 38, 6, 6))
        pygame.draw.rect(surf, (80, 80, 80), (38, 38, 6, 6))
        # Cabbages (Green leafy circles popping out)
        pygame.draw.circle(surf, (40, 140, 50), (14, 12), 8)
        pygame.draw.circle(surf, (60, 180, 70), (14, 12), 6)
        pygame.draw.circle(surf, (40, 140, 50), (28, 10), 9)
        pygame.draw.circle(surf, (60, 180, 70), (28, 10), 7)
        pygame.draw.circle(surf, (30, 120, 40), (36, 14), 7)
        pygame.draw.circle(surf, (50, 160, 60), (36, 14), 5)
        return surf

    @staticmethod
    def draw_bear():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Legs (Dark Brown)
        pygame.draw.rect(surf, (80, 50, 30), (12, 34, 8, 10), border_radius=2)
        pygame.draw.rect(surf, (80, 50, 30), (26, 34, 8, 10), border_radius=2)
        # Body (Dark Brown)
        pygame.draw.ellipse(surf, (100, 60, 35), (6, 12, 34, 26))
        # Chest (Light Brown patch)
        pygame.draw.ellipse(surf, (140, 95, 60), (14, 18, 18, 14))
        # Head (Dark Brown)
        pygame.draw.circle(surf, (100, 60, 35), (23, 13), 11)
        # Ears (Round)
        pygame.draw.circle(surf, (100, 60, 35), (13, 5), 4)
        pygame.draw.circle(surf, (140, 95, 60), (13, 5), 2)
        pygame.draw.circle(surf, (100, 60, 35), (33, 5), 4)
        pygame.draw.circle(surf, (140, 95, 60), (33, 5), 2)
        # Muzzle
        pygame.draw.ellipse(surf, (140, 95, 60), (18, 14, 10, 8))
        # Nose (Black)
        pygame.draw.ellipse(surf, (10, 10, 10), (21, 14, 4, 3))
        # Eyes (Grumpy small)
        pygame.draw.circle(surf, (255, 255, 255), (19, 10), 2)
        pygame.draw.circle(surf, (0, 0, 0), (19, 10), 1)
        pygame.draw.circle(surf, (255, 255, 255), (27, 10), 2)
        pygame.draw.circle(surf, (0, 0, 0), (27, 10), 1)
        return surf

    @staticmethod
    def draw_hiker():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Body (Green Coat)
        pygame.draw.ellipse(surf, (40, 100, 50), (8, 16, 32, 28))
        # Head (Peach skin)
        pygame.draw.circle(surf, (245, 200, 170), (24, 15), 9)
        # Brown Hair
        pygame.draw.arc(surf, (80, 50, 30), (14, 6, 20, 10), 0.1, 3.1, 4)
        # Eyes (Sad / Closed arches)
        pygame.draw.arc(surf, (0, 0, 0), (18, 12, 5, 4), 0.2, 3.0, 2)
        pygame.draw.arc(surf, (0, 0, 0), (25, 12, 5, 4), 0.2, 3.0, 2)
        # Frown mouth
        pygame.draw.arc(surf, (0, 0, 0), (20, 18, 8, 6), 0.2, 3.0, 2)
        # Bandage (White strip crossing forehead)
        pygame.draw.line(surf, (245, 245, 245), (16, 10), (32, 13), 3)
        # Crutch / bandage arm
        pygame.draw.line(surf, (245, 245, 245), (6, 24), (12, 34), 4) # Arm bandage
        # Boots
        pygame.draw.rect(surf, (70, 50, 40), (12, 42, 9, 6), border_radius=1)
        pygame.draw.rect(surf, (70, 50, 40), (27, 42, 9, 6), border_radius=1)
        return surf

    @staticmethod
    def draw_food():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Dark Wooden Crate
        pygame.draw.rect(surf, (110, 70, 30), (4, 12, 40, 32), border_radius=2)
        pygame.draw.line(surf, (70, 40, 10), (4, 22), (44, 22), 2)
        pygame.draw.line(surf, (70, 40, 10), (4, 32), (44, 32), 2)
        # Cross diagonals
        pygame.draw.line(surf, (80, 50, 20), (4, 12), (44, 44), 3)
        # Stencil "FOOD" text box
        pygame.draw.rect(surf, (240, 240, 240), (10, 20, 28, 14))
        # Mini letters (just pixels representing F-O-O-D)
        # Draw green letters or symbols
        pygame.draw.rect(surf, (200, 30, 30), (13, 23, 2, 8)) # F
        pygame.draw.rect(surf, (200, 30, 30), (15, 23, 3, 2))
        pygame.draw.rect(surf, (200, 30, 30), (15, 26, 2, 2))
        
        pygame.draw.rect(surf, (200, 30, 30), (20, 23, 3, 8), 1) # O
        pygame.draw.rect(surf, (200, 30, 30), (25, 23, 3, 8), 1) # O
        
        pygame.draw.rect(surf, (200, 30, 30), (30, 23, 2, 8)) # D
        pygame.draw.rect(surf, (200, 30, 30), (32, 23, 2, 2))
        pygame.draw.rect(surf, (200, 30, 30), (32, 29, 2, 2))
        pygame.draw.rect(surf, (200, 30, 30), (34, 25, 1, 4))
        return surf

    @staticmethod
    def draw_medic():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Red Uniform Body
        pygame.draw.ellipse(surf, (200, 40, 40), (8, 16, 32, 28))
        # Yellow belt / harness
        pygame.draw.rect(surf, (220, 220, 0), (8, 28, 32, 5))
        pygame.draw.line(surf, (220, 220, 0), (14, 16), (14, 28), 3)
        pygame.draw.line(surf, (220, 220, 0), (30, 16), (30, 28), 3)
        # Head (Peach skin)
        pygame.draw.circle(surf, (245, 200, 170), (24, 15), 9)
        # Eyes
        pygame.draw.circle(surf, (0, 0, 0), (21, 14), 2)
        pygame.draw.circle(surf, (0, 0, 0), (27, 14), 2)
        # Red Helmet
        pygame.draw.ellipse(surf, (220, 30, 30), (12, 4, 24, 11))
        pygame.draw.rect(surf, (220, 30, 30), (12, 9, 24, 3))
        # Boots (Black)
        pygame.draw.rect(surf, (20, 20, 20), (12, 42, 9, 6), border_radius=2)
        pygame.draw.rect(surf, (20, 20, 20), (27, 42, 9, 6), border_radius=2)
        return surf

    @staticmethod
    def draw_civilian():
        surf = pygame.Surface((48, 48), pygame.SRCALPHA)
        # Body (Yellow shirt)
        pygame.draw.ellipse(surf, (220, 180, 30), (8, 16, 32, 28))
        # Pants (Jeans blue)
        pygame.draw.rect(surf, (50, 90, 150), (10, 30, 28, 13))
        # Split legs
        pygame.draw.rect(surf, (0, 0, 0, 0), (22, 36, 4, 12))
        # Head (Peach skin)
        pygame.draw.circle(surf, (245, 200, 170), (24, 15), 9)
        # Hair (Black)
        pygame.draw.circle(surf, (30, 30, 30), (24, 10), 6)
        # Eyes
        pygame.draw.circle(surf, (0, 0, 0), (21, 15), 2)
        pygame.draw.circle(surf, (0, 0, 0), (27, 15), 2)
        # Smile
        pygame.draw.arc(surf, (0, 0, 0), (21, 15, 6, 5), 3.14, 0, 1)
        # Shoes (Brown)
        pygame.draw.rect(surf, (100, 70, 50), (11, 43, 8, 5), border_radius=1)
        pygame.draw.rect(surf, (100, 70, 50), (29, 43, 8, 5), border_radius=1)
        return surf

    @staticmethod
    def draw_raft():
        # Large texture (96x96 for 2x2 grid tiles)
        surf = pygame.Surface((96, 96), pygame.SRCALPHA)
        # Draw 5 horizontal logs (Brown)
        log_height = 18
        for i in range(5):
            y = 3 + i * 18
            # Draw log body
            pygame.draw.rect(surf, (150, 100, 50), (6, y, 84, log_height), border_radius=4)
            # Add wood grain lines
            pygame.draw.line(surf, (110, 70, 30), (12, y + 4), (80, y + 4), 2)
            pygame.draw.line(surf, (110, 70, 30), (20, y + 12), (72, y + 12), 1)
            # Log ends highlights
            pygame.draw.ellipse(surf, (170, 120, 70), (2, y, 8, log_height))
            pygame.draw.ellipse(surf, (130, 80, 30), (84, y, 8, log_height))
            pygame.draw.ellipse(surf, (110, 70, 30), (4, y + 4, 4, log_height - 8))
        
        # Tie together with rope lines (Grey)
        # Vertically on the sides
        pygame.draw.rect(surf, (80, 80, 80), (14, 2, 5, 92), border_radius=1)
        pygame.draw.rect(surf, (80, 80, 80), (77, 2, 5, 92), border_radius=1)
        # Diagonal crossovers for knots
        for i in range(4):
            y_mid = 18 + i * 18
            pygame.draw.line(surf, (60, 60, 60), (10, y_mid - 4), (22, y_mid + 4), 2)
            pygame.draw.line(surf, (60, 60, 60), (22, y_mid - 4), (10, y_mid + 4), 2)
            pygame.draw.line(surf, (60, 60, 60), (73, y_mid - 4), (85, y_mid + 4), 2)
            pygame.draw.line(surf, (60, 60, 60), (85, y_mid - 4), (73, y_mid + 4), 2)
        return surf

    @staticmethod
    def draw_tile_grass():
        surf = pygame.Surface((48, 48))
        surf.fill((110, 200, 90)) # Vibrant cartoon green
        # Tiny details
        # Grass blades
        pygame.draw.line(surf, (85, 175, 65), (8, 12), (10, 4), 2)
        pygame.draw.line(surf, (85, 175, 65), (10, 12), (14, 6), 2)
        pygame.draw.line(surf, (85, 175, 65), (32, 28), (34, 20), 2)
        pygame.draw.line(surf, (85, 175, 65), (34, 28), (38, 22), 2)
        
        # Little white flowers
        pygame.draw.circle(surf, (255, 255, 255), (16, 32), 2)
        pygame.draw.circle(surf, (255, 255, 255), (14, 30), 2)
        pygame.draw.circle(surf, (255, 255, 255), (18, 30), 2)
        pygame.draw.circle(surf, (255, 255, 255), (15, 28), 2)
        pygame.draw.circle(surf, (255, 255, 255), (17, 28), 2)
        pygame.draw.circle(surf, (255, 220, 0), (16, 30), 1) # Yellow center
        
        pygame.draw.circle(surf, (255, 255, 255), (40, 12), 2)
        pygame.draw.circle(surf, (255, 220, 0), (40, 12), 1)
        return surf

    @staticmethod
    def draw_tile_water():
        surf = pygame.Surface((48, 48))
        surf.fill((60, 150, 230)) # Water blue
        # Wave lines
        pygame.draw.arc(surf, (110, 190, 255), (4, 10, 20, 8), 3.14, 0, 2)
        pygame.draw.arc(surf, (110, 190, 255), (20, 10, 20, 8), 3.14, 0, 2)
        
        pygame.draw.arc(surf, (110, 190, 255), (12, 30, 20, 8), 3.14, 0, 2)
        return surf

    @staticmethod
    def draw_tile_rock():
        surf = GraphicsSynth.draw_tile_grass()
        # Rock shape (Grey cartoon stone with outline and shine)
        pygame.draw.ellipse(surf, (30, 30, 30), (4, 4, 40, 40)) # Outline
        pygame.draw.ellipse(surf, (120, 120, 120), (6, 6, 36, 36)) # Stone body
        pygame.draw.ellipse(surf, (150, 150, 150), (10, 10, 14, 10)) # Shine
        pygame.draw.ellipse(surf, (90, 90, 90), (18, 24, 20, 14)) # Shadow
        return surf

    @staticmethod
    def draw_tile_tree():
        surf = GraphicsSynth.draw_tile_grass()
        # Trunk (Brown rect)
        pygame.draw.rect(surf, (40, 25, 10), (21, 28, 6, 16))
        # Trunk outline
        pygame.draw.rect(surf, (90, 55, 20), (22, 28, 4, 16))
        # Foliage (Green circles overlapping)
        pygame.draw.circle(surf, (35, 110, 45), (24, 16), 14) # Outline/Backing
        pygame.draw.circle(surf, (45, 145, 60), (24, 15), 12)
        pygame.draw.circle(surf, (70, 180, 85), (20, 11), 8) # Highlighting puff
        return surf

    @staticmethod
    def draw_tile_dirt():
        surf = pygame.Surface((48, 48))
        surf.fill((160, 115, 80)) # Light brown dirt
        # Draw some speckles/grains
        pygame.draw.circle(surf, (120, 85, 55), (8, 14), 1.5)
        pygame.draw.circle(surf, (120, 85, 55), (22, 38), 1)
        pygame.draw.circle(surf, (120, 85, 55), (38, 20), 2)
        pygame.draw.circle(surf, (190, 150, 110), (14, 28), 1)
        pygame.draw.circle(surf, (190, 150, 110), (32, 10), 1.5)
        return surf

    @staticmethod
    def draw_tile_exit():
        surf = GraphicsSynth.draw_tile_grass()
        # Draw a beautiful rescue camp tent (White with red cross)
        # Shadow
        pygame.draw.ellipse(surf, (60, 120, 50), (4, 22, 40, 22))
        # Tent structure
        pygame.draw.polygon(surf, (60, 60, 60), [(24, 4), (6, 38), (42, 38)]) # Outline
        pygame.draw.polygon(surf, (240, 240, 240), [(24, 6), (8, 36), (40, 36)]) # Main canvas
        # Tent flap (Opening/Dark triangle inside)
        pygame.draw.polygon(surf, (60, 65, 70), [(24, 20), (16, 36), (32, 36)])
        # Flap lips (White open edges)
        pygame.draw.line(surf, (210, 210, 210), (24, 20), (14, 36), 2)
        pygame.draw.line(surf, (210, 210, 210), (24, 20), (34, 36), 2)
        # Red Cross on tent top
        pygame.draw.rect(surf, (220, 30, 30), (22, 10, 4, 8))
        pygame.draw.rect(surf, (220, 30, 30), (20, 12, 8, 4))
        return surf
