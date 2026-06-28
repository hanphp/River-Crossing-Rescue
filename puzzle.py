class PuzzleEntity:
    def __init__(self, name, display_name, image_name, is_worker=False):
        self.name = name
        self.display_name = display_name
        self.image_name = image_name
        self.is_worker = is_worker # Used for Level 3 categorization

    def __repr__(self):
        return self.display_name


class RaftPuzzle:
    def __init__(self, level_idx):
        self.level_idx = level_idx
        self.left_bank = []
        self.right_bank = []
        self.raft = []
        self.raft_pos = "left" # "left" or "right"
        self.moves = 0
        self.reset()

    def reset(self):
        self.left_bank.clear()
        self.right_bank.clear()
        self.raft.clear()
        self.raft_pos = "left"
        self.moves = 0

        if self.level_idx == 0:
            # Level 1: Rescuer + Dog + Goat + Cabbage
            self.left_bank = [
                PuzzleEntity("rescuer", "Rescuer", "player.png", is_worker=True),
                PuzzleEntity("dog", "Rescue Dog", "dog.png"),
                PuzzleEntity("goat", "Rescue Goat", "goat.png"),
                PuzzleEntity("cabbage", "Vegetables", "cabbage.png")
            ]
        elif self.level_idx == 1:
            # Level 2: Rescuer + Hiker + Dog + Bear + Food
            self.left_bank = [
                PuzzleEntity("rescuer", "Rescuer", "player.png", is_worker=True),
                PuzzleEntity("hiker", "Injured Hiker", "hiker.png"),
                PuzzleEntity("dog", "Rescue Dog", "dog.png"),
                PuzzleEntity("bear", "Wild Bear", "bear.png"),
                PuzzleEntity("food", "Food Supplies", "food.png")
            ]
        elif self.level_idx == 2:
            # Level 3: 3 Rescue Workers + 3 Survivors
            self.left_bank = [
                PuzzleEntity("worker1", "Rescue Worker A", "player.png", is_worker=True),
                PuzzleEntity("worker2", "Rescue Worker B", "player.png", is_worker=True),
                PuzzleEntity("worker3", "Rescue Worker C", "player.png", is_worker=True),
                PuzzleEntity("survivor1", "Survivor X", "civilian.png"),
                PuzzleEntity("survivor2", "Survivor Y", "civilian.png"),
                PuzzleEntity("survivor3", "Survivor Z", "civilian.png")
            ]

    def get_max_raft_capacity(self):
        # Level 1 and 2: Rescuer + 1 Passenger = 2 total
        # Level 3: 2 people total
        return 2

    def load_to_raft(self, entity):
        current_bank = self.left_bank if self.raft_pos == "left" else self.right_bank
        if entity in current_bank:
            if len(self.raft) < self.get_max_raft_capacity():
                current_bank.remove(entity)
                self.raft.append(entity)
                return True
        return False

    def unload_from_raft(self, entity):
        if entity in self.raft:
            current_bank = self.left_bank if self.raft_pos == "left" else self.right_bank
            self.raft.remove(entity)
            current_bank.append(entity)
            return True
        return False

    def cross(self):
        # Validate that someone is steering
        if self.level_idx in [0, 1]:
            # Rescuer must be on the raft to steer
            has_rescuer = any(e.name == "rescuer" for e in self.raft)
            if not has_rescuer:
                return False, "The Rescuer must be on the raft to steer it!"
        else:
            # Level 3: At least 1 person of any type must be on the raft
            if len(self.raft) == 0:
                return False, "The raft must have at least one person on board to steer!"

        # Perform crossing
        self.raft_pos = "right" if self.raft_pos == "left" else "left"
        self.moves += 1
        
        # Check safety of the state after crossing
        is_safe, reason = self.check_safety()
        return is_safe, reason

    def check_safety(self):
        # We need to evaluate the state of both banks.
        # Note: the raft is docked at one bank. The occupants of the raft are considered to be on that bank.
        left_combined = list(self.left_bank)
        right_combined = list(self.right_bank)
        
        if self.raft_pos == "left":
            left_combined.extend(self.raft)
        else:
            right_combined.extend(self.raft)

        # Helpers to check presence
        def has(bank, name):
            return any(e.name == name for e in bank)

        # LEVEL 1 SAFETY RULES
        if self.level_idx == 0:
            # Left Bank
            if has(left_combined, "dog") and has(left_combined, "goat") and not has(left_combined, "rescuer"):
                return False, "The Rescue Dog chased the Rescue Goat off the Left Bank!"
            if has(left_combined, "goat") and has(left_combined, "cabbage") and not has(left_combined, "rescuer"):
                return False, "The Rescue Goat ate the Vegetables on the Left Bank!"
            
            # Right Bank
            if has(right_combined, "dog") and has(right_combined, "goat") and not has(right_combined, "rescuer"):
                return False, "The Rescue Dog chased the Rescue Goat off the Right Bank!"
            if has(right_combined, "goat") and has(right_combined, "cabbage") and not has(right_combined, "rescuer"):
                return False, "The Rescue Goat ate the Vegetables on the Right Bank!"

        # LEVEL 2 SAFETY RULES
        elif self.level_idx == 1:
            # Bear & Hiker cannot be alone without Dog or Rescuer
            # Bear & Food cannot be alone without Dog or Rescuer
            for bank_name, bank in [("Left Bank", left_combined), ("Right Bank", right_combined)]:
                if has(bank, "bear") and has(bank, "hiker"):
                    if not has(bank, "rescuer") and not has(bank, "dog"):
                        return False, f"The Wild Bear attacked the Injured Hiker on the {bank_name}!"
                if has(bank, "bear") and has(bank, "food"):
                    if not has(bank, "rescuer") and not has(bank, "dog"):
                        return False, f"The Wild Bear ate the Food Supplies on the {bank_name}!"

        # LEVEL 3 SAFETY RULES (Missionaries and Cannibals)
        elif self.level_idx == 2:
            # On either bank, survivors (non-workers) must not outnumber workers, if there are workers present
            for bank_name, bank in [("Left Bank", left_combined), ("Right Bank", right_combined)]:
                workers = sum(1 for e in bank if e.is_worker)
                survivors = sum(1 for e in bank if not e.is_worker)
                if workers > 0 and survivors > workers:
                    return False, f"Survivors panicked and overwhelmed the Rescue Workers on the {bank_name}!"

        return True, "Safe"

    def is_solved(self):
        # Solved if all entities are on the right bank
        # (and raft is at the right bank, or raft is empty and everyone is on right bank)
        total_entities = 0
        if self.level_idx == 0:
            total_entities = 4
        elif self.level_idx == 1:
            total_entities = 5
        elif self.level_idx == 2:
            total_entities = 6

        return len(self.right_bank) == total_entities or (len(self.right_bank) + len(self.raft) == total_entities and self.raft_pos == "right")

    def get_hint(self):
        if self.level_idx == 0:
            return "Hint: First take the Goat across. Then return alone and take the Dog across, but be sure to bring the Goat back with you!"
        elif self.level_idx == 1:
            return "Hint: The Wild Bear is safe as long as the Rescuer or the Dog is nearby. Start by taking the Bear across, return, then take the Dog."
        elif self.level_idx == 2:
            return "Hint: Send 1 Worker and 1 Survivor first. Keep the number of survivors equal to or less than workers on both banks. Remember, anyone can row!"
