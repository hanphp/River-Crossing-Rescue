import os
import json

class Settings:
    def __init__(self):
        self.filename = "settings.json"
        self.width = 1024
        self.height = 768
        self.fps = 60
        
        # Default settings
        self.master_volume = 0.8
        self.music_volume = 0.6
        self.sfx_volume = 0.7
        self.fullscreen = False
        self.current_language = "EN"
        
        # Level states
        self.current_level_idx = 0
        
        self.load()

    def load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.master_volume = max(0.0, min(1.0, data.get("master_volume", 0.8)))
                    self.music_volume = max(0.0, min(1.0, data.get("music_volume", 0.6)))
                    self.sfx_volume = max(0.0, min(1.0, data.get("sfx_volume", 0.7)))
                    self.fullscreen = bool(data.get("fullscreen", False))
                    self.current_level_idx = int(data.get("current_level_idx", 0))
                    self.current_language = str(data.get("current_language", "EN"))
            except Exception:
                # If there's an error reading settings, fall back to defaults
                self.save()
        else:
            self.save()

    def save(self):
        data = {
            "master_volume": self.master_volume,
            "music_volume": self.music_volume,
            "sfx_volume": self.sfx_volume,
            "fullscreen": self.fullscreen,
            "current_level_idx": self.current_level_idx,
            "current_language": self.current_language
        }
        try:
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Error saving settings: {e}")

    def get_actual_music_volume(self):
        return self.master_volume * self.music_volume

    def get_actual_sfx_volume(self):
        return self.master_volume * self.sfx_volume
