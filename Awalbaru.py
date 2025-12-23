import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
import random
import math
import winsound
import time
from queue import Queue

class AstreonHD:
    def __init__(self, root):
        self.root = root
        self.root.title("ASTREON GAME, Projek Pemrograman Dasar")
        self.root.attributes("-fullscreen", True)
        self.cell_size = 40
        self.root.configure(bg="black")
        self.rows = 19
        self.cols = 19
        self.elapsed_time = 0
        self.game_active = False
        self.total_exp = 0
        self.intro_animating = False
        self.timer_after = None
        self.reached_finish = False

        try: 
            self.bg_loading = tk.PhotoImage(file="bg1.png")
        except Exception:
            self.bg_loading = None
        try:
            self.bg_menu = tk.PhotoImage(file="bg2.png")
        except Exception:
            self.bg_menu = None
        try:
            self.bg_result = tk.PhotoImage(file="bg3.png")
        except Exception:
            self.bg_result = None
            
        self.bg_loading_label = None
        self.bg_menu_label = None
        self.bg_result_label = None
        
        self.build_intro_screen()

    def build_intro_screen(self):
        self.root.configure(bg="black")
        self.title_shadow = tk.Label( self.root, text="ASTREON\nGAME", font=("ALGERIAN", 36, "bold"), fg= "#000000", bg="black")
        self.title_shadow.place(relx=0.5, rely=0.25, anchor="center")

        self.title_label= tk.Label(self.root,text="ASTREON\nGAME",font=("ALGERIAN", 36, "bold"),fg="#000000",bg="black")
        self.title_label.place(relx=0.5, rely=0.25, anchor="center")

        self.menu_container = tk.Frame(self.root, bg="black")
        self.menu_y_start = 1.2 
        self.menu_y_target = 0.60
        self.menu_y = self.menu_y_start
        self.menu_container.place(relx=0.5, rely=self.menu_y, anchor="center")

        self.subtitle_label = tk.Label(self.menu_container,text="TRAILS OF THE UNKNOWN", font=("ALGERIAN", 20),fg="#201000",bg="black")
        self.subtitle_label.pack(pady=(0, 15))

        self.start_button = tk.Button(self.menu_container, text="START GAME", font=("ALGERIAN", 18, "bold"), bg="#201010",fg="#000000", command=self.start_game, relief="raised", bd=5, padx=20,pady=10,)
        self.start_button.pack()

        self.intro_start_time = time.time()
        self.intro_zoom_duration = 2.0
        self.intro_animating = True
        self.root.after(16, self._intro_zoom_step)

    def _intro_zoom_step(self):
        if not self.intro_animating:
            return
        if (
            not hasattr(self, "title_label")
            or not self.title_label.winfo_exists()
            or not hasattr(self, "title_shadow")
            or not self.title_shadow.winfo_exists()):
            self.intro_animating = False
            return

        t = time.time() - self.intro_start_time
        dur = self.intro_zoom_duration

        k_raw = t / dur
        k_raw = max(0.0, min(1.0, k_raw))

        if k_raw <= 0.6:
            k = (k_raw / 0.6) * 0.4
        else:
            k = 0.4 + ((k_raw - 0.6) / 0.4) * 0.6
        k = max(0.0, min(1.0, k))
        
        min_title = 36
        max_title = 64
        size_title = int(min_title + (max_title - min_title) * k)
        self.title_label.config(font=("ALGERIAN", size_title, "bold"))
        self.title_shadow.config(font=("ALGERIAN", size_title, "bold"))
        
        if hasattr(self, "start_button") and self.start_button.winfo_exists():
            min_btn = 18
            max_btn = 26
            size_btn = int(min_btn + (max_btn - min_btn) * k)
            self.start_button.config(font=("ALGERIAN", size_btn, "bold"))
        
        r = int(30 + (245 - 30) * k)
        g = int(15 + (210 - 15) * k)
        b = int(0 + (120 - 0) * k)
        r = max(0, min(255, r))
        g = max(0, min(255, g))
        b = max(0, min(255, b))
        warna_main = f"#{r:02x}{g:02x}{b:02x}"

        rs = int(r * 0.35)
        gs = int(g * 0.35)
        bs = int(b * 0.35)
        warna_shadow = f"#{rs:02x}{gs:02x}{bs:02x}"

        self.title_label.config(fg=warna_main)
        self.title_shadow.config(fg=warna_shadow)

        if hasattr(self, "subtitle_label") and self.subtitle_label.winfo_exists():
            sr = int(80 + (230 - 80) * k)
            sg = int(40 + (170 - 40) * k)
            sb = int(0 + (60 - 0) * k)
            sr = max(0, min(255, sr))
            sg = max(0, min(255, sg))
            sb = max(0, min(255, sb))
            sub_warna = f"#{sr:02x}{sg:02x}{sb:02x}"
            self.subtitle_label.config(fg=sub_warna)

        if hasattr(self, "start_button") and self.start_button.winfo_exists():
            br = int(30 + (180 - 30) * k)
            bgc = int(10 + (120 - 10) * k)
            bb = int(10 + (80 - 10) * k)
            br = max(0, min(255, br))
            bgc = max(0, min(255, bgc))
            bb = max(0, min(255, bb))
            tombol_bg = f"#{br:02x}{bgc:02x}{bb:02x}"

            fr = int(0 + (240 - 0) * k)
            fg = int(0 + (240 - 0) * k)
            fb = int(0 + (240 - 0) * k)
            fr = max(0, min(255, fr))
            fg = max(0, min(255, fg))
            fb = max(0, min(255, fb))
            tombol_fg = f"#{fr:02x}{fg:02x}{fb:02x}"

            self.start_button.config(bg=tombol_bg, fg=tombol_fg)

        if hasattr(self, "menu_container") and self.menu_container.winfo_exists():
            self.menu_y = self.menu_y_start + (self.menu_y_target - self.menu_y_start) * k
            self.menu_container.place(relx=0.5, rely=self.menu_y, anchor="center")

        if k_raw >= 1.0:
            pulse_t = t - dur
            pulse = 0.5 + 0.5 * math.sin(pulse_t * 2.0)
            glow = int(220 + (255 - 220) * pulse)
            glow = max(0, min(255, glow))
            glow_warna = f"#{glow:02x}{glow:02x}{int(glow * 0.85):02x}"
            self.title_label.config(fg=glow_warna)

        if t < dur + 3.0 and self.intro_animating:
            self.root.after(30, self._intro_zoom_step)

    def start_game(self):
        for widget in [getattr(self, "title_shadow", None), getattr(self, "title_label", None), getattr(self, "menu_container", None)]:
            try:
                if widget is not None and widget.winfo_exists():
                    widget.destroy()
            except:
                pass

        self.loading_frame = tk.Frame(self.root, bg="black")
        self.loading_frame.pack(expand=True, fill="both")

        if self.bg_loading is not None:
            self.bg_loading_label = tk.Label(self.loading_frame, image=self.bg_loading)
            self.bg_loading_label.place(x=0, y=0, relwidth=1, relheight=1)
        else:
            self.bg_loading_label = None

        load_kotak = tk.Frame(self.loading_frame, bg="black")
        load_kotak.place(relx=0.5, rely=0.5, anchor="center")

        self.loading_label = tk.Label(load_kotak, text="Loading", font=("ALGERIAN", 14, "bold"), fg="white", bg="black" )
        self.loading_label.pack(pady=(0, 10))

        self.progress = ttk.Progressbar(load_kotak, orient="horizontal", length=400, mode="determinate")
        self.progress.pack()

        self._progress_value = 0
        self._loading_dot_state = 0
        self._animasi_loading()

    def _animasi_loading(self):
        if self._progress_value >= 100:
            try:
                self.loading_frame.destroy()
            except:
                pass
            self.menu_utama()
            return

        self._progress_value += random.randint(1, 4)
        if self._progress_value > 100:
            self._progress_value = 100
        self.progress["value"] = self._progress_value

        self._loading_dot_state = (self._loading_dot_state + 1) % 4
        dots = "." * self._loading_dot_state
        self.loading_label.config(text=f"Loading{dots}")

        self.root.after(240, self._animasi_loading)
        
    def menu_utama(self):
        if self.bg_menu_label is not None and self.bg_menu_label.winfo_exists():
            try:
                self.bg_menu_label.destroy()
            except:
                pass
            self.bg_menu_label = None

        if self.bg_menu is not None:
            self.bg_menu_label = tk.Label(self.root, image=self.bg_menu)
            self.bg_menu_label.place(x=0, y=0, relwidth=1, relheight=1)
            parent = self.bg_menu_label
        else:
            parent = self.root

        self.menu_frame = tk.Frame(parent, bg="black")
        self.menu_frame.place(relx=0.5, rely=0.45, anchor="center")

        kotak = tk.Frame(self.menu_frame, bg="black")
        kotak.pack()
        title = tk.Label(kotak, text="ASTREON GAME",   font=("ALGERIAN", 48, "bold"), fg="purple", bg="black", )
        title.pack(pady=(0, 20))

        tombol_frame = tk.Frame(kotak, bg="black")
        tombol_frame.pack()

        mulai_tombol = tk.Button(tombol_frame,text="MULAI",font=("ALGERIAN", 16, "bold"), width=12,bg="purple",fg="black", command=self._on_menu_mulai)
        mulai_tombol.grid(row=0, column=0, padx=12, pady=(0, 5))

        rules_tombol = tk.Button(tombol_frame, text="RULES",font=("ALGERIAN", 10),width=10,command=self._show_rules, bg="grey", fg="Black")
        rules_tombol.grid(row=1, column=0, pady=(5, 0))

        keluar_tombol = tk.Button(tombol_frame, text="KELUAR", font=("ALGERIAN", 10),width=10,bg="grey",fg="black", command=self.root.quit)
        keluar_tombol.grid(row=2, column=0, pady=(5, 0))

 
        
    def _show_rules(self):
        rules_text = (
            "✨ SELAMAT DATANG DI ASTREON HD! ✨\n\n"
            "🎯 TUJUAN:\n"
            "  - Capai titik FINISH (F) dari titik START (S) tanpa kehabisan HP!\n\n"
            
            "🕹️ KONTROL:\n"
            "  - Gerak: ↑ ↓ ← → atau W, A, S, D\n"
            "  - Gunakan item:\n"
            "      • Tekan H = Pakai Heal (pulihkan HP)\n"
            "      • Tekan F = Pakai Freeze (bekukan monster)\n"
            "  - Saat sampai di FINISH, tekan ENTER untuk menyelesaikan game.\n\n"
            
            "❤️ HP (Darah):\n"
            "  - Kamu mulai dengan 2 HP.\n"
            "  - Jika disentuh monster, HP berkurang 1.\n"
            "  - Jika HP habis → GAME OVER!\n"
            "  - Saat kena monster, kamu akan dikembalikan ke START.\n\n"
            
            "👾 MONSTER:\n"
            "  - Monster bergerak mengejarmu setiap kamu berjalan.\n"
            "  - Gunakan item FREEZE (F) untuk membekukannya selama 5 langkah.\n"
            "  - Di awal game, kamu langsung dapat 1 FREEZE gratis!\n\n"
            
            "🔵 TILE BIRU (Event):\n"
            "  - Jika menginjak tile biru, mini-game matematika muncul.\n"
            "  - Jawab benar → dapat item (Heal atau Freeze)!\n"
            "  - Jawab salah → tidak dapat hadiah.\n\n"
            
            "💡 TIPS:\n"
            "  - Kumpulkan item sebanyak mungkin!\n"
            "  - Hindari monster, tapi jangan takut coba rute cepat!\n"
            "  - Semakin cepat sampai ke FINISH, semakin tinggi rank-mu!\n\n"
            
            "🏆 RANK: S (≤60 detik) > A (≤75) > B (≤90) > C (>90)"
        )
        messagebox.showinfo("Rules", rules_text)

    def _on_menu_mulai(self):
        self._stop_game_loop()
        
        for widget in [getattr(self, "menu_frame", None), getattr(self, "bg_menu_label", None)]:
            try:
                if widget is not None and widget.winfo_exists():
                    widget.destroy()
            except:
                pass
        self.bg_menu_label = None
        self.launch_game()
        
    def launch_game(self):
        canvas_width = self.cols * self.cell_size
        canvas_height = self.rows * self.cell_size
        
        if hasattr(self, "kotak_frame") and self.kotak_frame.winfo_exists():
            self.kotak_frame.destroy()
            
        self.kotak_frame = tk.Frame(self.root, bg="black")
        self.kotak_frame.pack(pady=(10, 0))

        self.timer_label = tk.Label(self.kotak_frame,text="Time: 0 s",font=("ALGERIAN", 14, "bold"),fg="yellow",bg="black")
        self.timer_label.grid(row=0, column=0, padx=15)

        self.hp_label = tk.Label(self.kotak_frame,text="HP: 2/2",font=("ALGERIAN", 12, "bold"),fg="red",bg="black")
        self.hp_label.grid(row=0, column=1, padx=15)

        self.item_label = tk.Label(self.kotak_frame,text="Heal: 0 | Freeze: 0",font=("ALGERIAN", 12),fg="white",bg="black")
        self.item_label.grid(row=0, column=2, padx=15)

        self.monster_label = tk.Label(self.kotak_frame,text="Monster jauh.",font=("ALGERIAN", 12),fg="lightgreen",bg="black")
        self.monster_label.grid(row=0, column=3, padx=15)

        self.canvas = tk.Canvas(self.root,width=canvas_width,height=canvas_height,bg="black",highlightthickness=0)
        self.canvas.pack(pady=(10, 0))
        
        self.root.bind("<Up>", lambda _: self.move_player(0, -1))
        self.root.bind("<Down>", lambda _: self.move_player(0, 1))
        self.root.bind("<Left>", lambda _: self.move_player(-1, 0))
        self.root.bind("<Right>", lambda _: self.move_player(1, 0))
        self.root.bind("w", lambda _: self.move_player(0, -1))
        self.root.bind("W", lambda _: self.move_player(0, -1))
        self.root.bind("s", lambda _: self.move_player(0, 1))
        self.root.bind("S", lambda _: self.move_player(0, 1))
        self.root.bind("a", lambda _: self.move_player(-1, 0))
        self.root.bind("A", lambda _: self.move_player(-1, 0))
        self.root.bind("d", lambda _: self.move_player(1, 0))
        self.root.bind("D", lambda _: self.move_player(1, 0))

        self.root.bind("h", lambda _: self.use_heal())
        self.root.bind("H", lambda _: self.use_heal())
        self.root.bind("f", lambda _: self.use_freeze())
        self.root.bind("F", lambda _: self.use_freeze())
        self.root.bind("<Return>", lambda _: self.finish_game())

        self.new_game()
        self.game_active = True
        self.update_timer()

    def new_game(self):
        try:
            self.canvas.delete("all")
        except:
            pass

        self.map_data = [[1 for _ in range(self.cols)] for _ in range(self.rows)]

        self.start_x, self.start_y = 1, 1
        self.player_x, self.player_y = self.start_x, self.start_y
        self.target_x, self.target_y = self.cols - 2, self.rows - 2
        self.map_data[self.start_y][self.start_x] = 0

        def buat_jalan(x, y):
            dirs = [(2, 0), (-2, 0), (0, 2), (0, -2)]
            random.shuffle(dirs)
            for dx, dy in dirs:
                nx, ny = x + dx, y + dy
                if 1 <= nx < self.cols - 1 and 1 <= ny < self.rows - 1:
                    if self.map_data[ny][nx] == 1:
                        self.map_data[ny][nx] = 0
                        self.map_data[y + dy // 2][x + dx // 2] = 0
                        buat_jalan(nx, ny)

        buat_jalan(self.start_x, self.start_y)
        self.map_data[self.target_y][self.target_x] = 0

        self.mx, self.my = self.cols - 2, 1
        self.map_data[self.my][self.mx] = 0

        self.hp_max = 2
        self.hp = self.hp_max
        self.update_hp_label()

        self.heal_items = 0
        self.freeze_items = 1
        self.monster_frozen_steps = 0
        self.update_item_label()

        self.event_tiles = set()
        self.collected_events = set()

        while len(self.event_tiles) < 8:
            x = random.randrange(1, self.cols - 1)
            y = random.randrange(1, self.rows - 1)
            if self.map_data[y][x] == 0 and (x, y) not in (
                (self.start_x, self.start_y),
                (self.target_x, self.target_y),
                (self.mx, self.my),
                 ):
                self.event_tiles.add((x, y))

        self.elapsed_time = 0
        self.game_active = True
        self.reached_finish = False

        self.draw_map()
        self.draw_player()
        self.draw_monster()
        self.update_monster_indicator()

    def draw_map(self):
        self.canvas.delete("tile")

        for y in range(self.rows):
            for x in range(self.cols):
                px = x * self.cell_size
                py = y * self.cell_size

                if self.map_data[y][x] == 1:
                    color = "#5c3b22"  
                else:
                    color = "#b0b0b0"  

                self.canvas.create_rectangle(
                    px, py,
                    px + self.cell_size, py + self.cell_size,
                    fill=color,
                    outline="#000000",
                    tags="tile"
                )

                if (x, y) in self.event_tiles and (x, y) not in self.collected_events:
                    self.canvas.create_oval(
                        px + 12, py + 12,
                        px + self.cell_size - 12, py + self.cell_size - 12,
                        fill="#3399ff",
                        outline="#99ccff",
                        tags="tile"
                    )

                if x == self.start_x and y == self.start_y:
                    self.canvas.create_text(
                        px + self.cell_size / 2, py + self.cell_size / 2,
                        text="S",
                        font=("Algerian", 18, "bold"),
                        fill="cyan",
                        tags="tile"
                    )

                if x == self.target_x and y == self.target_y:
                    self.canvas.create_text(
                        px + self.cell_size / 2, py + self.cell_size / 2,
                        text="F",
                        font=("Arial", 18, "bold"),
                        fill="cyan",
                        tags="tile"
                    )

    def draw_player(self):
        self.canvas.delete("player")
        px = self.player_x * self.cell_size
        py = self.player_y * self.cell_size
        self.canvas.create_oval(px + 5, py + 5, px + self.cell_size - 5, py + self.cell_size - 5, outline="cyan",width=3,fill="black",tag="player" )

    def draw_monster(self):
        self.canvas.delete("monster")
        px = self.mx * self.cell_size
        py = self.my * self.cell_size
        self.canvas.create_rectangle(px + 6, py + 6, px + self.cell_size - 6, py + self.cell_size - 6, fill="red", tag="monster")

    def update_item_label(self):
        if hasattr(self, "item_label") and self.item_label.winfo_exists():
            self.item_label.config(text=f"Freeze: {self.freeze_items} | Heal: {self.heal_items}")

    def update_hp_label(self):
        if hasattr(self, "hp_label") and self.hp_label.winfo_exists():
            self.hp_label.config(text=f"HP: {self.hp}/{self.hp_max}")

    def sfx(self, type_):
        try:
            if type_ == "walk":
                winsound.Beep(900, 40)
            elif type_ == "hit":
                winsound.Beep(300, 80)
            elif type_ == "win":
                winsound.Beep(1200, 200)
        except:
            pass

    def move_player(self, dx, dy):
        if not hasattr(self, "map_data") or not self.game_active:
            return
        nx = self.player_x + dx
        ny = self.player_y + dy

        if self.map_data[ny][nx] == 1:
            self.sfx("hit")
            return

        self.player_x = nx
        self.player_y = ny
        self.draw_map()
        self.draw_player()
        self.sfx("walk")

        if (
            (self.player_x, self.player_y) in self.event_tiles
            and (self.player_x, self.player_y) not in self.collected_events):
            self.trigger_minigame(self.player_x, self.player_y)

        if nx == self.target_x and ny == self.target_y:
            self.reached_finish = True
            self.game_active = False
            messagebox.showinfo("Finish", "Kamu sampai di Finish!\nTekan ENTER untuk melihat hasil.")
            return 

        self.move_monster()

    def trigger_minigame(self, x, y):
        self.collected_events.add((x, y))
        a = random.randint(-20, 20)
        b = random.randint(-20, 20)
        correct = a * b

        quis = simpledialog.askinteger(
            "Mini Game", f"Hitung cepat:\n{a} * {b} = ?", parent=self.root)
        if quis == correct:
            item_type = random.choice(["heal", "freeze"])
            if item_type == "heal":
                self.heal_items += 1
                messagebox.showinfo("Hadiah!", "Kamu mendapat item Heal!\nTekan H untuk memakai." )
            else:
                self.freeze_items += 1
                messagebox.showinfo( "Hadiah!", "Kamu mendapat item Freeze!\nTekan F untuk memakai.")
            self.update_item_label()
        else:
            messagebox.showinfo("Oops", "Jawaban salah, tidak ada hadiah.")

        self.draw_map()
        self.draw_player()
        self.draw_monster()

    def use_heal(self):
        if not hasattr(self, "heal_items") or not self.game_active:
            return
        if self.heal_items <= 0:
            messagebox.showinfo("Item", "Kamu tidak punya item Heal.")
            return
        if self.hp >= self.hp_max:
            messagebox.showinfo("Item", "HP sudah penuh.")
            return
        self.heal_items -= 1
        self.hp = min(self.hp_max, self.hp + 1)
        self.update_item_label()
        self.update_hp_label()

    def use_freeze(self):
        if not hasattr(self, "freeze_items") or not self.game_active:
            return
        if self.freeze_items <= 0:
            messagebox.showinfo("Item", "Kamu tidak punya item Freeze.")
            return
        self.freeze_items -= 1
        self.monster_frozen_steps = 5
        self.update_item_label()
        messagebox.showinfo("Item", "Monster beku untuk 5 langkah!")
        
    def move_monster(self):
        if self.monster_frozen_steps > 0:
            self.monster_frozen_steps -= 1
            self.update_monster_indicator()
            return

        def find_shortest_path(start_x, start_y, end_x, end_y):
            if not (0 <= end_x < self.cols and 0 <= end_y < self.rows and self.map_data[end_y][end_x] == 0):
                return None
            queue = Queue()
            queue.put((start_x, start_y))
            
            parent = {(start_x, start_y): None} 
            
            while not queue.empty():
                curr_x, curr_y = queue.get()
                
                if curr_x == end_x and curr_y == end_y:
                    break

                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    next_x, next_y = curr_x + dx, curr_y + dy
                    
                    if ( 
                        0 <= next_x < self.cols 
                        and 0 <= next_y < self.rows 
                        and self.map_data[next_y][next_x] == 0
                        and (next_x, next_y) not in parent):
                        parent[(next_x, next_y)] = (curr_x, curr_y)
                        queue.put((next_x, next_y))
            
            path = []
            if (end_x, end_y) in parent:
                curr = (end_x, end_y)
                while curr is not None:
                    path.append(curr)
                    curr = parent.get(curr)
                path.reverse()
            return path
                
        path = find_shortest_path(self.mx, self.my, self.player_x, self.player_y)

        if path and len(path) > 1:
            self.mx, self.my = path[1]
        else:
            possible_moves = []
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nx = self.mx + dx
                ny = self.my + dy
                if 0 <= nx < self.cols and 0 <= ny < self.rows and self.map_data[ny][nx] == 0:
                    possible_moves.append((nx, ny))
            
            if possible_moves:
                self.mx, self.my = random.choice(possible_moves)

        self.draw_monster()
        self.update_monster_indicator()
        
        if (self.mx, self.my) == (self.player_x, self.player_y):
            self.hp -= 1
            self.update_hp_label()
            
            if self.hp <= 0:
                self.game_active = False
                self.sfx("hit") 
                messagebox.showwarning("GAME OVER", "HP habis! Kamu ditangkap monster!")
                self._stop_game_loop()
                self._from_result_back_to_menu()
                return
            else:
                self.sfx("hit") 
                messagebox.showwarning("Tertangkap!", f"Kamu diserang monster! HP -1\nSisa HP: {self.hp}/{self.hp_max}")
                self.player_x, self.player_y = self.start_x, self.start_y
                self.mx, self.my = self.cols - 2, 1
                self.draw_map()
                self.draw_player()
                self.draw_monster()

    def update_monster_indicator(self):
        if not hasattr(self, "monster_label") or not self.monster_label.winfo_exists():
            return
        jarak = abs(self.mx - self.player_x) + abs(self.my - self.player_y)
        if self.monster_frozen_steps > 0:
            text = f"Monster beku ({self.monster_frozen_steps} langkah)"
            color = "lightblue"
        elif jarak <= 3:
            text = "Monster sangat dekat!"
            color = "red"
        elif jarak <= 6:
            text = "Monster mendekat..."
            color = "orange"
        else:
            text = "Monster jauh."
            color = "lightgreen"
        self.monster_label.config(text=text, fg=color)

    def update_timer(self):
        try:
            if hasattr(self, "timer_label") and self.timer_label.winfo_exists():
                self.timer_label.config(text=f"Time: {self.elapsed_time} s")
        except:
            pass

        if self.game_active:
            self.elapsed_time += 1

        self.timer_after = self.root.after(1000, self.update_timer)
    
    def _stop_game_loop(self):
        if hasattr(self, 'timer_after') and self.timer_after is not None:
            try:
                self.root.after_cancel(self.timer_after)
            except:
                pass
        self.game_active = False
        self.timer_after = None
        
    def finish_game(self):
        if not getattr(self, "reached_finish", False):
            return
        
        self._stop_game_loop() 
        self.reached_finish = False 
        
        time_used = self.elapsed_time

        if time_used <= 60:
            rank = "S"
        elif time_used <= 75:
            rank = "A"
        elif time_used <= 90:
            rank = "B"
        else:
            rank = "C"

        base = {"S": 100, "A": 85, "B": 70, "C": 50}[rank]
        bonus = max(0, 60 - time_used)
        gained_exp = base + bonus
        self.total_exp += gained_exp

        self.show_result_screen(time_used, rank, gained_exp)

    def show_result_screen(self, time_used, rank, gained_exp):
        for widget in [getattr(self, "canvas", None),     getattr(self, "kotak_frame", None),]:
            try:
                if widget is not None and widget.winfo_exists():
                    widget.destroy()
            except:
                pass

        for seq in ("<Up>", "<Down>", "<Left>", "<Right>", "w", "W", "a", "A", "s", "S", "d", "D", "h", "H", "f", "F", "<Return>" ):
            self.root.unbind(seq)

        if self.bg_result_label is not None and self.bg_result_label.winfo_exists():
            try:
                self.bg_result_label.destroy()
            except:
                pass
            self.bg_result_label = None

        if self.bg_result is not None:
            self.bg_result_label = tk.Label(self.root, image=self.bg_result)
            self.bg_result_label.place(x=0, y=0, relwidth=1, relheight=1)
            parent = self.bg_result_label
        else:
            parent = self.root

        self.result_frame = tk.Frame(parent, bg="black")
        self.result_frame.place(relx=0.5, rely=0.2, anchor="n")

        title = tk.Label(self.result_frame,text="HASIL PETUALANGAN",font=("ALGERIAN", 32, "bold"),fg="silver",bg="black")
        title.pack(pady=(40, 20))

        info = tk.Label(self.result_frame, text=f"Waktu: {time_used} detik\nRank: {rank}", font=("Arial", 16),fg="white",bg="black", justify="center",)
        info.pack(pady=10)

        stars_frame = tk.Frame(self.result_frame, bg="black")
        stars_frame.pack(pady=10)

        star_count = {"S": 5, "A": 4, "B": 3, "C": 2}[rank]
        for i in range(5):
            color = "gold" if i < star_count else "#2C2C2C"
            tk.Label(stars_frame,text="★",font=("ALGERIAN", 32),fg=color,bg="black", ).pack(side="left", padx=5)

        exp_text = tk.Label(self.result_frame,text=f"EXP didapat: {gained_exp}",font=("ALGERIAN", 14),fg="white",bg="black",)
        exp_text.pack(pady=(30, 5))

        self.exp_canvas = tk.Canvas(self.result_frame,width=320, height=40, bg="black",highlightthickness=0)
        self.exp_canvas.pack()

        self.exp_canvas.create_rectangle(10, 10, 310, 30, outline="white")
        self.exp_fill = self.exp_canvas.create_rectangle( 10, 10, 10, 30, fill="green", width=0)

        self._exp_current = 10
        self._exp_target = 10 + min(300, gained_exp * 3)

        self.animate_exp_bar()

        btn_frame = tk.Frame(self.result_frame, bg="black")
        btn_frame.pack(pady=40)

        retry_btn = tk.Button(btn_frame,text="Main Lagi",font=("ALGERIAN", 14, "bold"),command=self._from_result_play_again)
        retry_btn.grid(row=0, column=0, padx=10)

        menu_btn = tk.Button(btn_frame,text="Kembali ke Menu Utama",font=("ALGERIAN", 14, "bold"),command=self._from_result_back_to_menu,)
        menu_btn.grid(row=0, column=1, padx=10)

    def animate_exp_bar(self):
        if self._exp_current >= self._exp_target:
            return

        self._exp_current += 5
        if self._exp_current > self._exp_target:
            self._exp_current = self._exp_target

        self.exp_canvas.coords(self.exp_fill, 10, 10, self._exp_current, 30)
        self.root.after(20, self.animate_exp_bar)

    def _from_result_play_again(self):
        for widget in [getattr(self, "result_frame", None),getattr(self, "bg_result_label", None),]:
            try:
                if widget is not None and widget.winfo_exists():
                    widget.destroy()
            except:
                pass
        self.bg_result_label = None
        self.launch_game()

    def _from_result_back_to_menu(self):
        for widget in [
            getattr(self, "result_frame", None),
            getattr(self, "bg_result_label", None),
            getattr(self, "kotak_frame", None),
            getattr(self, "canvas", None),
        ]:
            try:
                if widget is not None and widget.winfo_exists():
                    widget.destroy()
            except:
                pass
        self.bg_result_label = None
        self.menu_utama()


if __name__ == "__main__":

    root = tk.Tk()
    root.geometry("1200x800")
    root.configure(bg="black")
    app = AstreonHD(root)
    root.mainloop()