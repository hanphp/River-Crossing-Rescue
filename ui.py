import pygame

TRANSLATIONS = {
    # Main Menu & General Buttons
    "Start Mission": {"MS": "Mula Misi"},
    "Instructions": {"MS": "Arahan"},
    "Settings": {"MS": "Tetapan"},
    "Credits": {"MS": "Penghargaan"},
    "Exit Game": {"MS": "Keluar Permainan"},
    "Back": {"MS": "Kembali"},
    "Quit Game": {"MS": "Keluar Game"},
    "Main Menu": {"MS": "Menu Utama"},
    "Close Settings": {"MS": "Tutup Tetapan"},
    "Resume Mission": {"MS": "Sambung Misi"},
    "Restart Level": {"MS": "Mula Semula Tahap"},
    "Restart": {"MS": "Mula Semula"},
    "Hint": {"MS": "Petunjuk"},
    "View Hint": {"MS": "Lihat Petunjuk"},
    "Exit to Map": {"MS": "Keluar ke Peta"},
    "CROSS RIVER": {"MS": "SEBERANG SUNGAI"},
    "Next Level": {"MS": "Tahap Seterusnya"},
    "Play Again (Level 1)": {"MS": "Main Semula (Tahap 1)"},
    "Deploy to Shore": {"MS": "Hantar ke Tebing"},
    "Pause (Esc)": {"MS": "Jeda (Esc)"},
    
    # Headers and Titles
    "RIVER CROSSING": {"MS": "SEBERANG SUNGAI"},
    "RESCUE MISSION": {"MS": "MISI MENYELAMAT"},
    "Rescue Instructions": {"MS": "Arahan Menyelamat"},
    "Settings Menu": {"MS": "Menu Tetapan"},
    "Mission Settings": {"MS": "Tetapan Misi"},
    "Mission Paused": {"MS": "Misi Dijeda"},
    "Mission Credits": {"MS": "Penghargaan Misi"},
    "Rescue Hint": {"MS": "Petunjuk Menyelamat"},
    "Rescue Info": {"MS": "Info Penyelamat"},
    "Safety Warning": {"MS": "Amaran Keselamatan"},
    "Capacity Warning": {"MS": "Amaran Kapasiti"},
    "Incident Report": {"MS": "Laporan Insiden"},
    "Rescue Command": {"MS": "Arahan Penyelamat"},
    "Rescue Dispatch: Mission 1": {"MS": "Hantaran Penyelamat: Misi 1"},
    "Rescue Dispatch: Mission 2": {"MS": "Hantaran Penyelamat: Misi 2"},
    "Rescue Dispatch: Mission 3": {"MS": "Hantaran Penyelamat: Misi 3"},
    "Mission Complete": {"MS": "Misi Selesai"},
    
    # Volume and Toggles
    "Master Volume": {"MS": "Volum Utama"},
    "Music Volume": {"MS": "Volum Muzik"},
    "SFX Volume": {"MS": "Volum SFX"},
    "Fullscreen Mode": {"MS": "Mod Skrin Penuh"},
    
    # Characters and Items
    "Rescuer": {"MS": "Penyelamat"},
    "Rescue Dog": {"MS": "Anjing Penyelamat"},
    "Rescue Goat": {"MS": "Kambing Penyelamat"},
    "Vegetables": {"MS": "Sayur-sayuran"},
    "Injured Hiker": {"MS": "Pendaki Tercedera"},
    "Wild Bear": {"MS": "Beruang Liar"},
    "Food Supplies": {"MS": "Bekalan Makanan"},
    "Rescue Worker A": {"MS": "Pekerja Penyelamat A"},
    "Rescue Worker B": {"MS": "Pekerja Penyelamat B"},
    "Rescue Worker C": {"MS": "Pekerja Penyelamat C"},
    "Survivor X": {"MS": "Mangsa X"},
    "Survivor Y": {"MS": "Mangsa Y"},
    "Survivor Z": {"MS": "Mangsa Z"},
    
    # HUD / Stats
    "CURRENT MISSION: Level 1": {"MS": "MISI KINI: Tahap 1"},
    "CURRENT MISSION: Level 2": {"MS": "MISI KINI: Tahap 2"},
    "CURRENT MISSION: Level 3": {"MS": "MISI KINI: Tahap 3"},
    "Raft Crossings": {"MS": "Lintasan Rakit"},
    "Time Elapsed": {"MS": "Masa Berlalu"},
    "Press SPACE / E to use raft control panel": {"MS": "Tekan SPACE / E untuk guna panel kawalan rakit"},
    "Rescue Target: Get all team members and items to the Right Bank safely.": {"MS": "Sasaran Menyelamat: Bawa semua ahli pasukan dan barang ke Tebing Kanan dengan selamat."},
    "Raft Crossings Used": {"MS": "Lintasan Rakit Digunakan"},
    "Time Taken": {"MS": "Masa Diambil"},
    
    # Warnings and Popups
    "The Rescuer must be on the raft to steer it!": {"MS": "Penyelamat mestilah berada di atas rakit untuk mengemudinya!"},
    "The raft must have at least one person on board to steer!": {"MS": "Rakit mestilah mempunyai sekurang-kurangnya seorang di atasnya untuk mengemudi!"},
    "The raft is full! It can only carry up to 2 items/people.": {"MS": "Rakit penuh! Ia hanya boleh membawa sehingga 2 barang/orang."},
    "You cannot access the rescue helicopter yet. You must first transport all stranded people and materials safely to this side using the raft!": {"MS": "Anda tidak boleh menaiki helikopter penyelamat lagi. Anda mesti menyeberangkan semua orang dan barang yang terkandas ke sini dahulu menggunakan rakit!"},
    "Mission Successful! All cargo and team members have been safely transported across the river.\n\nClick anywhere to return to the rescue site.": {"MS": "Misi Berjaya! Semua kargo dan ahli pasukan telah berjaya diseberangkan dengan selamat.\n\nKlik di mana-mana untuk kembali ke tapak penyelamatan."},
    
    # Failure Incidents
    "The Rescue Dog chased the Rescue Goat off the Left Bank!": {"MS": "Anjing Penyelamat mengejar Kambing Penyelamat keluar dari Tebing Kiri!"},
    "The Rescue Goat ate the Vegetables on the Left Bank!": {"MS": "Kambing Penyelamat memakan Sayur-sayuran di Tebing Kiri!"},
    "The Rescue Dog chased the Rescue Goat off the Right Bank!": {"MS": "Anjing Penyelamat mengejar Kambing Penyelamat keluar dari Tebing Kanan!"},
    "The Rescue Goat ate the Vegetables on the Right Bank!": {"MS": "Kambing Penyelamat memakan Sayur-sayuran di Tebing Kanan!"},
    "The Wild Bear attacked the Injured Hiker on the Left Bank!": {"MS": "Beruang Liar menyerang Pendaki Tercedera di Tebing Kiri!"},
    "The Wild Bear ate the Food Supplies on the Left Bank!": {"MS": "Beruang Liar memakan Bekalan Makanan di Tebing Kiri!"},
    "The Wild Bear attacked the Injured Hiker on the Right Bank!": {"MS": "Beruang Liar menyerang Pendaki Tercedera di Tebing Kanan!"},
    "The Wild Bear ate the Food Supplies on the Right Bank!": {"MS": "Beruang Liar memakan Bekalan Makanan di Tebing Kanan!"},
    "Survivors panicked and overwhelmed the Rescue Workers on the Left Bank!": {"MS": "Mangsa panik dan mengatasi Pekerja Penyelamat di Tebing Kiri!"},
    "Survivors panicked and overwhelmed the Rescue Workers on the Right Bank!": {"MS": "Mangsa panik dan mengatasi Pekerja Penyelamat di Tebing Kanan!"},
    
    # Level Intros
    "LEVEL 1: Animal Rescue\n\nA flash flood is rising! Your first rescue mission is to safely transport a Rescue Dog, a Rescue Goat, and a crate of Vegetables across the river using a small raft.\n\nRaft Capacity: Rescuer + 1 passenger/item.\n\nSafety Constraints:\n- Do NOT leave the Rescue Dog alone with the Rescue Goat (the dog will chase it).\n- Do NOT leave the Rescue Goat alone with the Vegetables (the goat will eat them).\n\nInteract with the raft control panel on the shore to start the puzzle!": {
        "MS": "TAHAP 1: Menyelamat Haiwan\n\nBanjir kilat sedang meningkat! Misi penyelamatan pertama anda adalah membawa Anjing Penyelamat, Kambing Penyelamat, dan peti Sayuran menyeberangi sungai dengan selamat menggunakan rakit kecil.\n\nKapasiti Rakit: Penyelamat + 1 penumpang/barang.\n\nHad Keselamatan:\n- JANGAN tinggalkan Anjing Penyelamat dengan Kambing Penyelamat bersendirian (anjing akan mengejar kambing).\n- JANGAN tinggalkan Kambing Penyelamat dengan Sayur-sayuran bersendirian (kambing akan memakan sayur).\n\nBerinteraksi dengan panel kawalan rakit untuk memulakan teka-teki!"
    },
    "LEVEL 2: Forest Rescue\n\nAn injured hiker is trapped on the bank, and a wild bear is roaming nearby. You must transport the Injured Hiker, a Rescue Dog, the Wild Bear, and a crate of Food Supplies to the other side.\n\nRaft Capacity: Rescuer + 1 passenger/item.\n\nSafety Constraints:\n- Do NOT leave the Wild Bear alone with the Injured Hiker unless the Rescue Dog is present to guard.\n- Do NOT leave the Wild Bear alone with the Food Supplies unless the Rescue Dog is present to guard.\n\nThe Bear is safe if the Rescuer is on the same bank, but if the Rescuer leaves, only the Dog can keep the Bear at bay!": {
        "MS": "TAHAP 2: Menyelamat Hutan\n\nSeorang pendaki tercedera terkandas di tebing, dan seekor beruang liar merayau berhampiran. Anda mesti membawa Pendaki Tercedera, Anjing Penyelamat, Beruang Liar, dan peti Bekalan Makanan ke seberang.\n\nKapasiti Rakit: Penyelamat + 1 penumpang/barang.\n\nHad Keselamatan:\n- JANGAN tinggalkan Beruang Liar bersama Pendaki Tercedera melainkan Anjing Penyelamat ada bersama untuk mengawal.\n- JANGAN tinggalkan Beruang Liar bersama Bekalan Makanan melainkan Anjing Penyelamat ada bersama untuk mengawal.\n\nBeruang itu selamat jika Penyelamat berada di tebing yang sama, tetapi jika Penyelamat pergi, hanya Anjing yang boleh mengawal Beruang!"
    },
    "LEVEL 3: Missionaries and Cannibals (Rescue Edition)\n\nA major flood has stranded 3 Survivors. You have 3 Rescue Workers (including yourself) to help evacuate them. You must transport everyone across the river.\n\nRaft Capacity: Up to 2 people total. Any 1 or 2 people can row the raft.\n\nSafety Constraints:\n- The stranded survivors are highly panicked. On either bank, the number of Survivors must NEVER exceed the number of Rescue Workers present. Otherwise, the survivors will panic and overwhelm the workers!\n- If a bank has 0 Rescue Workers, the survivors are safe (no workers to overwhelm).\n\nInteract with the raft to solve the final puzzle!": {
        "MS": "TAHAP 3: Pekerja & Mangsa (Edisi Menyelamat)\n\nBanjir besar telah menyebabkan 3 Mangsa terkandas. Anda mempunyai 3 Pekerja Penyelamat (termasuk diri anda) untuk membantu memindahkan mereka. Anda mesti membawa semua orang menyeberangi sungai.\n\nKapasiti Rakit: Sehingga 2 orang sahaja. Mana-mana 1 atau 2 orang boleh mengayuh rakit.\n\nHad Keselamatan:\n- Mangsa terkandas berada dalam keadaan panik. Di mana-mana tebing, bilangan Mangsa mestilah TIDAK MELEBIHI bilangan Pekerja Penyelamat. Jika tidak, mangsa akan panik dan mengatasi pekerja!\n- Jika tebing mempunyai 0 Pekerja Penyelamat, mangsa adalah selamat (tiada pekerja untuk diatasi).\n\nBerinteraksi dengan rakit untuk menyelesaikan teka-teki terakhir!"
    },
    
    # Level Objectives
    "Objective: Interact with the raft control panel at the Left Dock.": {
        "MS": "Objektif: Berinteraksi dengan panel kawalan rakit di Dok Kiri."
    },
    "Objective: Coordinate the evacuation. Use the raft to get all four across safely.": {
        "MS": "Objektif: Atur pemindahan. Gunakan rakit untuk membawa keempat-empat menyeberang dengan selamat."
    },
    "Objective: Transport all 3 Rescue Workers and 3 Survivors safely to the right bank.": {
        "MS": "Objektif: Bawa semua 3 Pekerja Penyelamat dan 3 Mangsa dengan selamat ke tebing kanan."
    },
    
    # Hints
    "Hint: First take the Goat across. Return empty. Then take the Dog, and bring the Goat back. Then take the Vegetables, and finally return for the Goat.": {
        "MS": "Petunjuk: Mula-mula bawa Kambing menyeberang. Kembali kosong. Kemudian bawa Anjing, dan bawa Kambing kembali. Kemudian bawa Sayur-sayuran, dan akhirnya kembali untuk mengambil Kambing."
    },
    "Hint: Start by taking the Bear across. Return empty, then take the Dog. Return with the Bear. Next, take the Hiker. Return empty. Finally, take the Food, and then return for the Bear.": {
        "MS": "Petunjuk: Mulakan dengan membawa Beruang menyeberang. Kembali kosong, kemudian bawa Anjing. Kembali bersama Beruang. Seterusnya, bawa Pendaki. Kembali kosong. Akhirnya, bawa Makanan, dan kemudian kembali untuk mengambil Beruang."
    },
    "Hint: Start by sending 1 Worker and 1 Survivor across. Have the Worker return. Then send 2 Survivors across. Have 1 Survivor return...": {
        "MS": "Petunjuk: Mulakan dengan menghantar 1 Pekerja dan 1 Mangsa menyeberang. Minta Pekerja itu kembali. Kemudian hantar 2 Mangsa menyeberang. Minta 1 Mangsa kembali..."
    },
    
    # Victory Screen Subtitles
    "RESCUE MISSION SUCCESS!": {"MS": "MISI MENYELAMAT BERJAYA!"},
    "MISSION 1 COMPLETE!": {"MS": "MISI 1 SELESAI!"},
    "MISSION 2 COMPLETE!": {"MS": "MISI 2 SELESAI!"},
    "MISSION 3 COMPLETE!": {"MS": "MISI 3 SELESAI!"},
    "You evacuated everyone safely!": {"MS": "Anda memindahkan semua orang dengan selamat!"},
    "All targets safely crossed the river!": {"MS": "Semua sasaran berjaya menyeberang sungai dengan selamat!"},
    
    # Extra Credits Translations
    "GIVING A BIG APPLAUSE FOR MADAM ASIAH": {"MS": "TEPUKAN GEMURUH UNTUK MADAM ASIAH"},
    "Teach me lots about Python!": {"MS": "Banyak mengajar saya tentang Python!"},
    "From SARAH NAYLI": {"MS": "Dari SARAH NAYLI"},
    "Thank you madam for all words of wisdom": {"MS": "Terima kasih madam atas segala nasihat bijaksana"},
    "This is the exiting language ever": {"MS": "Ini adalah bahasa yang paling menyeronokkan"},
    "extra mark cikit madammmm": {"MS": "markah lebih sikit madammmm"},
    "pecah otak dah saya nak cari coding perfect untuk game ni": {"MS": "pecah otak dah saya nak cari coding sempurna untuk game ni"},
    "Thank you for playing! <3": {"MS": "Terima kasih kerana bermain! <3"},

    # Instructions Screen Long Text
    "Welcome to the River Crossing Rescue Mission! As a Rescue Worker, your objective is to transport stranded survivors, animals, and emergency kits from the Left Bank to the Right Bank.\n\nEXPLORATION PHASE:\n- Move around the map using WASD or the ARROW KEYS.\n- Talk to characters on the shore by walking near them.\n- To trigger a crossing operation, walk up to the RAFT DOCK / CONTROL PANEL on the water's edge and press SPACE or E.\n\nPUZZLE CROSSING PHASE:\n- An interactive crossing interface will overlay the screen.\n- Click on characters on the current bank to LOAD them onto the raft.\n- Click on characters on the raft to UNLOAD them back to the bank.\n- Click CROSS RIVER to send the raft to the other side.\n- If your bank state violates safety guidelines (e.g. Dog left with Goat, or Survivors outnumbering Workers), the mission fails and the puzzle resets!\n- Solve the puzzle to return to the map. Then walk to the RESCUE TENT (exit) on the Right Bank to secure victory!": {
        "MS": "Selamat datang ke Misi Menyelamat Seberang Sungai! Sebagai Pekerja Penyelamat, objektif anda adalah untuk memindahkan mangsa terkandas, haiwan, dan kit kecemasan dari Tebing Kiri ke Tebing Kanan.\n\nFASA PENEROKAAN:\n- Bergerak di sekitar peta menggunakan WASD atau KUNCI ANAK PANAH.\n- Bercakap dengan watak di tebing dengan berjalan berhampiran mereka.\n- Untuk memulakan operasi menyeberang, berjalan ke DOK RAKIT / PANEL KAWALAN di tepi air dan tekan SPACE atau E.\n\nFASA TEKA-TEKI MENYEBERANG:\n- Antara muka menyeberang interaktif akan dipaparkan di skrin.\n- Klik pada watak di tebing semasa untuk MEMAINKAN mereka ke atas rakit.\n- Klik pada watak di atas rakit untuk MENURUNKAN mereka kembali ke tebing.\n- Klik SEBERANG SUNGAI untuk menghantar rakit ke seberang.\n- Jika keadaan tebing anda melanggar garis panduan keselamatan (cth. Anjing ditinggalkan bersama Kambing, atau Mangsa melebihi Pekerja), misi gagal dan teka-teki akan bermula semula!\n- Selesaikan teka-teki untuk kembali ke peta. Kemudian berjalan ke KHEMAH PENYELAMAT (keluar) di Tebing Kanan untuk mencapai kemenangan!"
    },

    # Gameplay Dialogues and Bank States
    "Current Bank": {"MS": "Tebing Kini"},
    "LEFT": {"MS": "KIRI"},
    "RIGHT": {"MS": "KANAN"},
    "LEFT BANK": {"MS": "TEBING KIRI"},
    "RIGHT BANK": {"MS": "TEBING KANAN"},
    "Hint: ": {"MS": "Petunjuk: "},
    "I need to get across. Talk to the dock panel to coordinate loading. Remember:": {
        "MS": "Saya perlu menyeberang. Bercakap dengan panel dok untuk menyelaraskan pemuatan. Ingat:"
    },
    "Congratulations, Campaign Completed!": {"MS": "Tahniah, Kempen Selesai!"},
    "Ready for the next deployment?": {"MS": "Sedia untuk penempatan seterusnya?"},
    "Language: EN": {"MS": "Bahasa: EN"},
    "Language: MS": {"MS": "Bahasa: MS"},
}

def translate(text, lang="EN"):
    if lang == "EN":
        return text
    entry = TRANSLATIONS.get(text)
    if entry:
        return entry.get(lang, text)
    return text

def wrap_text(text, font, max_width):
    paragraphs = text.split('\n')
    lines = []
    for paragraph in paragraphs:
        words = paragraph.split(' ')
        current_line = []
        for word in words:
            if not word and not current_line:
                continue
            current_line.append(word)
            test_str = ' '.join(current_line)
            if font.size(test_str)[0] > max_width:
                if len(current_line) > 1:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    lines.append(' '.join(current_line))
                    current_line = []
        if current_line:
            lines.append(' '.join(current_line))
    return lines

class Button:
    def __init__(self, x, y, width, height, text, callback, color=(40, 170, 180), hover_color=(50, 200, 210), text_color=(255, 255, 255), font_size=24, border_radius=10, enabled=True):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.callback = callback
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.font = pygame.font.Font(None, font_size)
        self.border_radius = border_radius
        self.enabled = enabled
        
        self.is_hovered = False
        self.is_pressed = False

    def handle_event(self, event, audio_mgr):
        if not self.enabled:
            return False

        mouse_pos = pygame.mouse.get_pos()
        was_hovered = self.is_hovered
        self.is_hovered = self.rect.collidepoint(mouse_pos)

        # Hover sound trigger
        if self.is_hovered and not was_hovered:
            audio_mgr.play_sfx("hover")

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_hovered:
                self.is_pressed = True
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.is_pressed:
                self.is_pressed = False
                if self.rect.collidepoint(event.pos):
                    audio_mgr.play_sfx("click")
                    self.callback()
                    return True
            self.is_pressed = False
        return False

    def draw(self, surface, lang="EN"):
        # Draw shadow for 3D cartoon style
        shadow_rect = self.rect.copy()
        shadow_rect.y += 4
        
        # Color choice
        if not self.enabled:
            main_color = (150, 150, 150)
            shadow_color = (100, 100, 100)
        elif self.is_hovered:
            main_color = self.hover_color
            shadow_color = tuple(max(0, c - 40) for c in self.hover_color)
        else:
            main_color = self.color
            shadow_color = tuple(max(0, c - 40) for c in self.color)

        if self.is_pressed and self.enabled:
            # When pressed, it shifts down to overlay its shadow
            pygame.draw.rect(surface, shadow_color, shadow_rect, border_radius=self.border_radius)
            draw_rect = shadow_rect
        else:
            pygame.draw.rect(surface, shadow_color, shadow_rect, border_radius=self.border_radius)
            pygame.draw.rect(surface, main_color, self.rect, border_radius=self.border_radius)
            # Add thin outline
            pygame.draw.rect(surface, (20, 20, 20), self.rect, width=2, border_radius=self.border_radius)
            draw_rect = self.rect

        # Draw text
        translated_text = translate(self.text, lang)
        text_surf = self.font.render(translated_text, True, self.text_color)
        text_rect = text_surf.get_rect(center=draw_rect.center)
        surface.blit(text_surf, text_rect)


class Slider:
    def __init__(self, x, y, width, height, label, min_val, max_val, current_val, callback, font_size=22):
        self.rect = pygame.Rect(x, y, width, height)
        self.label = label
        self.min_val = min_val
        self.max_val = max_val
        self.value = current_val
        self.callback = callback
        self.font = pygame.font.Font(None, font_size)
        
        # Track handle status
        self.handle_radius = 12
        self.dragging = False
        self.update_handle_pos()

    def update_handle_pos(self):
        fraction = (self.value - self.min_val) / (self.max_val - self.min_val)
        self.handle_x = self.rect.x + int(fraction * self.rect.width)
        self.handle_y = self.rect.centery

    def handle_event(self, event):
        mouse_pos = pygame.mouse.get_pos()
        handle_rect = pygame.Rect(self.handle_x - self.handle_radius, self.handle_y - self.handle_radius, self.handle_radius * 2, self.handle_radius * 2)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if handle_rect.collidepoint(mouse_pos) or self.rect.collidepoint(mouse_pos):
                self.dragging = True
                self.update_value_from_mouse(mouse_pos[0])
                return True
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.dragging:
                self.dragging = False
                return True
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self.update_value_from_mouse(mouse_pos[0])
                return True
        return False

    def update_value_from_mouse(self, mouse_x):
        fraction = (mouse_x - self.rect.x) / self.rect.width
        fraction = max(0.0, min(1.0, fraction))
        self.value = self.min_val + fraction * (self.max_val - self.min_val)
        self.update_handle_pos()
        self.callback(self.value)

    def draw(self, surface, lang="EN"):
        # Draw label
        translated_label = translate(self.label, lang)
        label_surf = self.font.render(f"{translated_label}: {int(self.value * 100)}%", True, (40, 40, 40))
        surface.blit(label_surf, (self.rect.x, self.rect.y - 20))

        # Draw track shadow
        track_shadow = pygame.Rect(self.rect.x, self.rect.y + 1, self.rect.width, self.rect.height)
        pygame.draw.rect(surface, (200, 200, 200), track_shadow, border_radius=4)
        # Draw track
        pygame.draw.rect(surface, (230, 230, 230), self.rect, border_radius=4)
        pygame.draw.rect(surface, (40, 40, 40), self.rect, width=2, border_radius=4)

        # Draw filled part
        filled_width = self.handle_x - self.rect.x
        if filled_width > 0:
            filled_rect = pygame.Rect(self.rect.x, self.rect.y, filled_width, self.rect.height)
            pygame.draw.rect(surface, (40, 170, 180), filled_rect, border_radius=4)
            pygame.draw.rect(surface, (40, 40, 40), filled_rect, width=2, border_radius=4)

        # Draw handle
        pygame.draw.circle(surface, (30, 30, 30), (self.handle_x, self.handle_y + 2), self.handle_radius) # shadow
        pygame.draw.circle(surface, (255, 100, 0), (self.handle_x, self.handle_y), self.handle_radius) # handle
        pygame.draw.circle(surface, (255, 255, 255), (self.handle_x - 3, self.handle_y - 3), 3) # highlight
        pygame.draw.circle(surface, (40, 40, 40), (self.handle_x, self.handle_y), self.handle_radius, width=2)


class Toggle:
    def __init__(self, x, y, width, height, label, current_val, callback, font_size=22):
        self.rect = pygame.Rect(x, y, width, height)
        self.label = label
        self.value = current_val
        self.callback = callback
        self.font = pygame.font.Font(None, font_size)

    def handle_event(self, event, audio_mgr):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) or pygame.Rect(self.rect.x - 120, self.rect.y, 120, self.rect.height).collidepoint(event.pos):
                self.value = not self.value
                audio_mgr.play_sfx("click")
                self.callback(self.value)
                return True
        return False

    def draw(self, surface, lang="EN"):
        # Draw label
        translated_label = translate(self.label, lang)
        label_surf = self.font.render(translated_label, True, (40, 40, 40))
        surface.blit(label_surf, (self.rect.x - 130, self.rect.y + 4))

        # Switch slot background
        shadow_rect = self.rect.copy()
        shadow_rect.y += 2
        pygame.draw.rect(surface, (200, 200, 200), shadow_rect, border_radius=12)
        pygame.draw.rect(surface, (230, 230, 230), self.rect, border_radius=12)
        pygame.draw.rect(surface, (40, 40, 40), self.rect, width=2, border_radius=12)

        # Switch knob
        knob_radius = self.rect.height // 2 - 3
        if self.value:
            # Draw green slide
            slide_rect = pygame.Rect(self.rect.x, self.rect.y, self.rect.width, self.rect.height)
            pygame.draw.rect(surface, (110, 200, 90), slide_rect, border_radius=12)
            pygame.draw.rect(surface, (40, 40, 40), slide_rect, width=2, border_radius=12)
            knob_x = self.rect.right - knob_radius - 4
        else:
            knob_x = self.rect.x + knob_radius + 4

        knob_y = self.rect.centery

        # Draw knob shadow and body
        pygame.draw.circle(surface, (40, 40, 40), (knob_x, knob_y + 1), knob_radius)
        pygame.draw.circle(surface, (255, 255, 255), (knob_x, knob_y), knob_radius)
        pygame.draw.circle(surface, (40, 40, 40), (knob_x, knob_y), knob_radius, width=2)


class DialoguePopup:
    def __init__(self, x, y, width, height, text, title="Rescue Info"):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.title = title
        self.font_title = pygame.font.Font(None, 28)
        self.font_body = pygame.font.Font(None, 22)
        self.visible = True

    def draw(self, surface, lang="EN"):
        if not self.visible:
            return

        # Draw box shadow
        shadow_rect = self.rect.copy()
        shadow_rect.y += 6
        pygame.draw.rect(surface, (40, 45, 50), shadow_rect, border_radius=15)

        # Draw main box (white/light-grey cartoon speech bubble look)
        pygame.draw.rect(surface, (245, 245, 240), self.rect, border_radius=15)
        # Outline
        pygame.draw.rect(surface, (40, 40, 40), self.rect, width=4, border_radius=15)

        # Draw title bar line
        title_y = self.rect.y + 35
        pygame.draw.line(surface, (40, 40, 40), (self.rect.x + 10, title_y), (self.rect.right - 10, title_y), 2)

        # Render Title
        translated_title = translate(self.title, lang)
        title_surf = self.font_title.render(translated_title, True, (220, 30, 30))
        surface.blit(title_surf, (self.rect.x + 15, self.rect.y + 10))

        # Render Body (wrapped text)
        max_body_width = self.rect.width - 30
        translated_text = translate(self.text, lang)
        lines = wrap_text(translated_text, self.font_body, max_body_width)

        line_y = title_y + 15
        for line in lines:
            if line_y + 20 > self.rect.bottom - 10:
                break # Avoid overflow
            line_surf = self.font_body.render(line, True, (40, 40, 40))
            surface.blit(line_surf, (self.rect.x + 15, line_y))
            line_y += 22
