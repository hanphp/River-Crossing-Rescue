import pygame
class LevelData:
    def __init__(self, level_idx):
        self.level_idx = level_idx
        self.cols = 21
        self.rows = 16
        self.tile_size = 48
        
        # Grid layout (0: Grass, 1: Water, 2: Rock, 3: Tree, 4: Dirt, 5: Exit)
        # Default map grid template:
        # Left Bank: cols 0-7. River: cols 8-11. Right Bank: cols 12-20.
        self.grid = []
        self.player_start_pos = (150, 360) # pixels (x, y)
        self.raft_trigger_rect = (7 * 48, 7 * 48, 48, 96) # rect on Left Dock
        self.right_dock_pos = (12 * 48, 7 * 48) # spawn point on right side
        self.exit_pos = (19, 12) # grid cell (col, row)
        self.npcs = []
        self.dialogue_intro = ""
        self.objective_text = ""
        self.hint_text = ""
        
        self.setup_level()

    def setup_level(self):
        # Generate default outer walls (Trees and Rocks)
        grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        
        # Border boundaries
        for r in range(self.rows):
            grid[r][0] = 3 # Trees on left border
            grid[r][self.cols-1] = 3 # Trees on right border
        for c in range(self.cols):
            grid[0][c] = 3 # Trees on top
            grid[self.rows-1][c] = 3 # Trees on bottom

        # Draw the River in the middle (columns 8, 9, 10, 11)
        for r in range(self.rows):
            for c in range(8, 12):
                grid[r][c] = 1 # Water
                
        # Draw some dirt paths
        # Left Bank dirt path leading to the dock
        for c in range(1, 8):
            grid[7][c] = 4
            grid[8][c] = 4
        # Right Bank dirt path leading to exit
        for c in range(12, 19):
            grid[7][c] = 4
            grid[8][c] = 4
        for r in range(8, 13):
            grid[r][19] = 4
            grid[r][18] = 4
            
        # Place Exit Tent at exit pos
        grid[self.exit_pos[1]][self.exit_pos[0]] = 5

        if self.level_idx == 0:
            # Level 1 specific layout
            # Add some rocks/trees as decoration/obstacles on Left/Right banks
            grid[3][3] = 2 # Rock
            grid[4][3] = 2
            grid[11][4] = 3 # Tree
            grid[5][15] = 3
            grid[10][16] = 2
            
            self.dialogue_intro = (
                "LEVEL 1: Animal Rescue\n\n"
                "A flash flood is rising! Your first rescue mission is to safely transport a Rescue Dog, a Rescue Goat, and a crate of Vegetables across the river using a small raft.\n\n"
                "Raft Capacity: Rescuer + 1 passenger/item.\n\n"
                "Safety Constraints:\n"
                "- Do NOT leave the Rescue Dog alone with the Rescue Goat (the dog will chase it).\n"
                "- Do NOT leave the Rescue Goat alone with the Vegetables (the goat will eat them).\n\n"
                "Interact with the raft control panel on the shore to start the puzzle!"
            )
            self.objective_text = "Objective: Interact with the raft control panel at the Left Dock."
            self.hint_text = "Hint: First take the Goat across. Return empty. Then take the Dog, and bring the Goat back. Then take the Vegetables, and finally return for the Goat."
            
            # Setup NPCs on Left bank
            self.npcs = [
                {"name": "dog", "display_name": "Rescue Dog", "image_name": "dog.png", "grid_pos": (3, 6)},
                {"name": "goat", "display_name": "Rescue Goat", "image_name": "goat.png", "grid_pos": (2, 8)},
                {"name": "cabbage", "display_name": "Vegetables", "image_name": "cabbage.png", "grid_pos": (4, 9)}
            ]

        elif self.level_idx == 1:
            # Level 2 specific layout (More obstacles)
            grid[2][4] = 3
            grid[3][4] = 3
            grid[11][3] = 2
            grid[12][3] = 2
            grid[5][14] = 3
            grid[6][14] = 3
            grid[11][15] = 2
            
            self.dialogue_intro = (
                "LEVEL 2: Forest Rescue\n\n"
                "An injured hiker is trapped on the bank, and a wild bear is roaming nearby. You must transport the Injured Hiker, a Rescue Dog, the Wild Bear, and a crate of Food Supplies to the other side.\n\n"
                "Raft Capacity: Rescuer + 1 passenger/item.\n\n"
                "Safety Constraints:\n"
                "- Do NOT leave the Wild Bear alone with the Injured Hiker unless the Rescue Dog is present to guard.\n"
                "- Do NOT leave the Wild Bear alone with the Food Supplies unless the Rescue Dog is present to guard.\n\n"
                "The Bear is safe if the Rescuer is on the same bank, but if the Rescuer leaves, only the Dog can keep the Bear at bay!"
            )
            self.objective_text = "Objective: Coordinate the evacuation. Use the raft to get all four across safely."
            self.hint_text = "Hint: Start by taking the Bear across. Return empty, then take the Dog. Return with the Bear. Next, take the Hiker. Return empty. Finally, take the Food, and then return for the Bear."
            
            self.npcs = [
                {"name": "hiker", "display_name": "Injured Hiker", "image_name": "hiker.png", "grid_pos": (2, 6)},
                {"name": "dog", "display_name": "Rescue Dog", "image_name": "dog.png", "grid_pos": (3, 9)},
                {"name": "bear", "display_name": "Wild Bear", "image_name": "bear.png", "grid_pos": (5, 5)},
                {"name": "food", "display_name": "Food Supplies", "image_name": "food.png", "grid_pos": (2, 10)}
            ]

        elif self.level_idx == 2:
            # Level 3 specific layout (High difficulty)
            grid[4][2] = 3
            grid[12][4] = 3
            grid[3][16] = 2
            grid[10][15] = 3
            
            self.dialogue_intro = (
                "LEVEL 3: Missionaries and Cannibals (Rescue Edition)\n\n"
                "A major flood has stranded 3 Survivors. You have 3 Rescue Workers (including yourself) to help evacuate them. You must transport everyone across the river.\n\n"
                "Raft Capacity: Up to 2 people total. Any 1 or 2 people can row the raft.\n\n"
                "Safety Constraints:\n"
                "- The stranded survivors are highly panicked. On either bank, the number of Survivors must NEVER exceed the number of Rescue Workers present. Otherwise, the survivors will panic and overwhelm the workers!\n"
                "- If a bank has 0 Rescue Workers, the survivors are safe (no workers to overwhelm).\n\n"
                "Interact with the raft to solve the final puzzle!"
            )
            self.objective_text = "Objective: Transport all 3 Rescue Workers and 3 Survivors safely to the right bank."
            self.hint_text = "Hint: Start by sending 1 Worker and 1 Survivor across. Have the Worker return. Then send 2 Survivors across. Have 1 Survivor return..."
            
            # The NPCs on Left bank are 2 other Rescue Workers and 3 Survivors. The Player starts as the 3rd Rescue Worker.
            self.npcs = [
                {"name": "worker1", "display_name": "Rescue Worker A", "image_name": "player.png", "grid_pos": (2, 5)},
                {"name": "worker2", "display_name": "Rescue Worker B", "image_name": "player.png", "grid_pos": (3, 5)},
                {"name": "survivor1", "display_name": "Survivor X", "image_name": "civilian.png", "grid_pos": (2, 9)},
                {"name": "survivor2", "display_name": "Survivor Y", "image_name": "civilian.png", "grid_pos": (3, 10)},
                {"name": "survivor3", "display_name": "Survivor Z", "image_name": "civilian.png", "grid_pos": (4, 9)}
            ]

        # Cache obstacle bounding boxes (rects in pixel coords)
        self.obstacles = []
        for r in range(self.rows):
            for c in range(self.cols):
                tile = grid[r][c]
                if tile in [1, 2, 3]: # Water, Rock, Tree
                    self.obstacles.append(pygame.Rect(c * self.tile_size, r * self.tile_size, self.tile_size, self.tile_size))
                    
        self.grid = grid
