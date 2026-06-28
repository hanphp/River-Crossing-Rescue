import os
import math
import struct
import wave
import pygame

# Helper to convert MIDI note numbers to frequency
def midi_to_freq(note):
    if note == 0:
        return 0.0
    return 440.0 * (2.0 ** ((note - 69) / 12.0))

class AudioSynth:
    @staticmethod
    def generate_all_assets(sounds_dir):
        if not os.path.exists(sounds_dir):
            os.makedirs(sounds_dir)

        # List of assets to check/generate
        assets = {
            "click.wav": lambda path: AudioSynth.gen_sfx(path, 0.06, 1200, 600, 0.4, 'sine'),
            "hover.wav": lambda path: AudioSynth.gen_sfx(path, 0.04, 800, 800, 0.15, 'sine'),
            "walk.wav": lambda path: AudioSynth.gen_sfx(path, 0.08, 140, 50, 0.3, 'triangle'),
            "success.wav": lambda path: AudioSynth.gen_chime(path),
            "error.wav": lambda path: AudioSynth.gen_sfx(path, 0.25, 180, 100, 0.5, 'square'),
            "menu_music.wav": lambda path: AudioSynth.gen_menu_music(path),
            "game_music.wav": lambda path: AudioSynth.gen_game_music(path),
            "victory_music.wav": lambda path: AudioSynth.gen_victory_music(path)
        }

        for filename, generator in assets.items():
            filepath = os.path.join(sounds_dir, filename)
            if not os.path.exists(filepath):
                print(f"Generating audio asset: {filename}...")
                generator(filepath)

    @staticmethod
    def gen_sfx(filepath, duration, start_freq, end_freq, volume=0.5, wave_type='sine'):
        sample_rate = 22050
        with wave.open(filepath, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sample_rate)
            
            num_samples = int(duration * sample_rate)
            phase = 0.0
            for i in range(num_samples):
                t = i / num_samples
                freq = start_freq + (end_freq - start_freq) * t
                phase += 2.0 * math.pi * freq / sample_rate
                if phase > 2.0 * math.pi:
                    phase -= 2.0 * math.pi
                    
                if wave_type == 'sine':
                    val = math.sin(phase)
                elif wave_type == 'square':
                    val = 1.0 if phase < math.pi else -1.0
                elif wave_type == 'triangle':
                    val = 2.0 * (phase / (2.0 * math.pi)) - 1.0
                    if phase > math.pi:
                        val = 2.0 - val
                else:
                    val = math.sin(phase)
                    
                # Envelope: simple linear fade-out
                envelope = 1.0 - t
                sample = int(val * envelope * volume * 32767)
                w.writeframesraw(struct.pack('<h', sample))

    @staticmethod
    def gen_chime(filepath):
        sample_rate = 22050
        duration = 0.6
        notes = [523.25, 659.25, 783.99, 1046.50]  # C5, E5, G5, C6
        
        with wave.open(filepath, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sample_rate)
            
            num_samples = int(duration * sample_rate)
            # Mix the notes together to create a harmony
            for i in range(num_samples):
                t = i / sample_rate
                val = 0.0
                for idx, freq in enumerate(notes):
                    # Each note starts slightly delayed
                    delay = idx * 0.08
                    if t >= delay:
                        note_t = (t - delay) / (duration - delay)
                        envelope = math.exp(-6.0 * note_t)  # Exponential decay
                        val += math.sin(2.0 * math.pi * freq * (t - delay)) * envelope
                        
                val /= len(notes)  # Avoid clipping
                sample = int(val * 0.4 * 32767)
                w.writeframesraw(struct.pack('<h', sample))

    @staticmethod
    def gen_menu_music(filepath):
        # A simple upbeat 8-bit arpeggiated loop (4 chords)
        sample_rate = 22050
        note_duration = 0.16  # 160ms per note
        chords = [
            [60, 64, 67, 72], # C Major
            [57, 60, 64, 69], # A Minor
            [53, 57, 60, 65], # F Major
            [55, 59, 62, 67]  # G Major
        ]
        
        # Build melody sequence by repeating chords
        melody = []
        for _ in range(2): # Repeat the whole chord loop twice
            for chord in chords:
                # Play arpeggio up and down
                melody.extend([chord[0], chord[1], chord[2], chord[3], chord[2], chord[1]])
        
        with wave.open(filepath, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sample_rate)
            
            for note in melody:
                freq = midi_to_freq(note)
                num_samples = int(note_duration * sample_rate)
                phase = 0.0
                for i in range(num_samples):
                    t = i / num_samples
                    phase += 2.0 * math.pi * freq / sample_rate
                    if phase > 2.0 * math.pi:
                        phase -= 2.0 * math.pi
                    
                    # triangle wave for a warm retro sound
                    val = 2.0 * (phase / (2.0 * math.pi)) - 1.0
                    if phase > math.pi:
                        val = 2.0 - val
                        
                    # ADSR envelope
                    envelope = 1.0
                    if t < 0.1:
                        envelope = t / 0.1
                    elif t > 0.8:
                        envelope = (1.0 - t) / 0.2
                        
                    sample = int(val * envelope * 0.25 * 32767)
                    w.writeframesraw(struct.pack('<h', sample))

    @staticmethod
    def gen_game_music(filepath):
        # A calm, slow, relaxing ambient music loop
        sample_rate = 22050
        note_duration = 0.4  # 400ms per note
        # Soft A-minor chord progression
        chords = [
            [57, 64, 67, 72], # Am7
            [53, 60, 64, 69], # Fmaj7
            [55, 62, 67, 71], # G6
            [57, 64, 67, 72]  # Am7
        ]
        
        melody = []
        for chord in chords:
            melody.extend([chord[0], 0, chord[1], chord[2], chord[3], chord[2], chord[1], 0])
            
        with wave.open(filepath, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sample_rate)
            
            for note in melody:
                freq = midi_to_freq(note)
                num_samples = int(note_duration * sample_rate)
                phase = 0.0
                for i in range(num_samples):
                    t = i / num_samples
                    if freq == 0:
                        val = 0.0
                    else:
                        phase += 2.0 * math.pi * freq / sample_rate
                        if phase > 2.0 * math.pi:
                            phase -= 2.0 * math.pi
                        val = math.sin(phase)
                        
                    # Envelope with slow attack and slow release
                    envelope = 1.0
                    if t < 0.2:
                        envelope = t / 0.2
                    elif t > 0.7:
                        envelope = (1.0 - t) / 0.3
                        
                    sample = int(val * envelope * 0.22 * 32767)
                    w.writeframesraw(struct.pack('<h', sample))

    @staticmethod
    def gen_victory_music(filepath):
        sample_rate = 22050
        # Fanfare!
        notes = [
            (60, 0.12), (60, 0.12), (60, 0.12), (60, 0.24),
            (64, 0.24), (62, 0.24), (64, 0.24), (67, 0.24),
            (72, 0.60)
        ]
        
        with wave.open(filepath, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sample_rate)
            
            for note, duration in notes:
                freq = midi_to_freq(note)
                num_samples = int(duration * sample_rate)
                phase = 0.0
                for i in range(num_samples):
                    t = i / num_samples
                    phase += 2.0 * math.pi * freq / sample_rate
                    if phase > 2.0 * math.pi:
                        phase -= 2.0 * math.pi
                    
                    # Square wave mixed with sine for punchy fanfare
                    val_sq = 1.0 if phase < math.pi else -1.0
                    val_sin = math.sin(phase)
                    val = 0.3 * val_sq + 0.7 * val_sin
                    
                    envelope = 1.0
                    if t < 0.1:
                        envelope = t / 0.1
                    elif t > 0.8:
                        envelope = (1.0 - t) / 0.2
                        
                    sample = int(val * envelope * 0.3 * 32767)
                    w.writeframesraw(struct.pack('<h', sample))


class AudioManager:
    def __init__(self, settings, sounds_dir="assets/sounds"):
        self.settings = settings
        self.sounds_dir = sounds_dir
        
        # Initialize mixer
        pygame.mixer.init()
        
        # Pre-generate assets if needed
        AudioSynth.generate_all_assets(self.sounds_dir)
        
        # Load sound effects
        self.sounds = {
            "click": pygame.mixer.Sound(os.path.join(self.sounds_dir, "click.wav")),
            "hover": pygame.mixer.Sound(os.path.join(self.sounds_dir, "hover.wav")),
            "walk": pygame.mixer.Sound(os.path.join(self.sounds_dir, "walk.wav")),
            "success": pygame.mixer.Sound(os.path.join(self.sounds_dir, "success.wav")),
            "error": pygame.mixer.Sound(os.path.join(self.sounds_dir, "error.wav"))
        }
        
        self.music_files = {
            "menu": os.path.join(self.sounds_dir, "menu_music.wav"),
            "game": os.path.join(self.sounds_dir, "game_music.wav"),
            "victory": os.path.join(self.sounds_dir, "victory_music.wav")
        }
        
        self.current_music = None
        self.target_music_volume = self.settings.get_actual_music_volume()
        
        # Apply initial volumes
        self.update_volumes()

    def play_sfx(self, name):
        if name in self.sounds:
            sound = self.sounds[name]
            sound.set_volume(self.settings.get_actual_sfx_volume())
            sound.play()

    def play_music(self, name, loop=True):
        if name not in self.music_files:
            return
            
        file_path = self.music_files[name]
        if self.current_music == name:
            # Already playing this track, make sure volume is correct
            pygame.mixer.music.set_volume(self.settings.get_actual_music_volume())
            return
            
        # Stop existing music with a quick fadeout
        pygame.mixer.music.fadeout(400)
        
        # Load and play new track
        try:
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.set_volume(self.settings.get_actual_music_volume())
            pygame.mixer.music.play(-1 if loop else 0)
            self.current_music = name
        except Exception as e:
            print(f"Error playing music {name}: {e}")

    def update_volumes(self):
        # Update SFX volumes
        sfx_vol = self.settings.get_actual_sfx_volume()
        for sound in self.sounds.values():
            sound.set_volume(sfx_vol)
            
        # Update Music volume
        music_vol = self.settings.get_actual_music_volume()
        pygame.mixer.music.set_volume(music_vol)

    def stop_music(self):
        pygame.mixer.music.stop()
        self.current_music = None
