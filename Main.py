import pygame
import sys
import json
import os
import hashlib
from enum import Enum
from datetime import datetime

pygame.init()

# Screen dimensions
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("⚡ Ultimate Quiz Game ⚡")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (41, 128, 185)
GREEN = (46, 204, 113)
RED = (231, 76, 60)
YELLOW = (241, 196, 15)
GRAY = (52, 73, 94)
LIGHT_BLUE = (52, 152, 219)
DARK_GRAY = (44, 62, 80)

# Fonts
font_title = pygame.font.Font(None, 48)
font_question = pygame.font.Font(None, 36)
font_button = pygame.font.Font(None, 28)
font_score = pygame.font.Font(None, 32)
font_small = pygame.font.Font(None, 20)

clock = pygame.time.Clock()
FPS = 60

DATA_FILE = "quiz_data.json"

# 100 Questions
questions = [
    {"q": "What is the capital of France?", "o": ["Berlin","Madrid","Paris","Rome"], "a": 2},
    {"q": "5 * 6 = ?", "o": ["30","25","35","40"], "a": 0},
    {"q": "Largest planet?", "o": ["Earth","Jupiter","Mars","Venus"], "a": 1},
    {"q": "HTML stands for?", "o": ["Hyper Trainer ML","Hyper Text Markup Language","High Text Machine","None"], "a": 1},
    {"q": "Python is?", "o": ["Snake","Language","Car","Game"], "a": 1},
    {"q": "2*4 = ?", "o": ["6","8","9","12"], "a": 1},
    {"q": "Water formula?", "o": ["CO2","H2O","O2","NaCl"], "a": 1},
    {"q": "Fastest land animal?", "o": ["Lion","Cheetah","Tiger","Wolf"], "a": 1},
    {"q": "AI means?", "o": ["Artificial Ice","Artificial Intelligence","Auto Input","None"], "a": 1},
    {"q": "Square root of 81?", "o": ["7","8","9","10"], "a": 2},
    {"q": "Earth is planet number?", "o": ["1","2","3","4"], "a": 2},
    {"q": "CPU stands for?", "o": ["Central Processing Unit","Computer Personal Unit","Core Program","None"], "a": 0},
    {"q": "3 + 7 = ?", "o": ["9","10","11","12"], "a": 1},
    {"q": "Sun is a?", "o": ["Planet","Star","Moon","Asteroid"], "a": 1},
    {"q": "CSS used for?", "o": ["Styling","Cooking","Gaming","Hardware"], "a": 0},
    {"q": "Binary of 2?", "o": ["10","11","01","00"], "a": 0},
    {"q": "RAM is?", "o": ["Storage","Memory","CPU","OS"], "a": 1},
    {"q": "Color of sky?", "o": ["Blue","Red","Green","Yellow"], "a": 0},
    {"q": "10 / 2 = ?", "o": ["3","4","5","6"], "a": 2},
    {"q": "First month?", "o": ["Jan","Feb","Mar","Apr"], "a": 0},
    {"q": "Python creator?", "o": ["Elon","Guido","Bill","Mark"], "a": 1},
    {"q": "RGB stands for?", "o": ["Red Green Blue","Run Go Back","Random Graph","None"], "a": 0},
    {"q": "7 - 2 = ?", "o": ["4","5","6","3"], "a": 1},
    {"q": "Moon is?", "o": ["Star","Planet","Satellite","Sun"], "a": 2},
    {"q": "4 * 4 = ?", "o": ["12","14","16","18"], "a": 2},
    {"q": "Capital of Italy?", "o": ["Rome","Paris","Berlin","Madrid"], "a": 0},
    {"q": "Hacker color theme?", "o": ["Green","Pink","Orange","White"], "a": 0},
    {"q": "100 / 10 = ?", "o": ["5","10","20","15"], "a": 1},
    {"q": "Keyboard is?", "o": ["Input","Output","CPU","RAM"], "a": 0},
    {"q": "AI uses?", "o": ["Learning","Cooking","Driving only","Painting"], "a": 0},
    {"q": "What is 9 * 8?", "o": ["72","70","80","75"], "a": 0},
    {"q": "Capital of Spain?", "o": ["Barcelona","Valencia","Madrid","Seville"], "a": 2},
    {"q": "Largest ocean?", "o": ["Atlantic","Indian","Arctic","Pacific"], "a": 3},
    {"q": "2 + 2 = ?", "o": ["3","4","5","6"], "a": 1},
    {"q": "DNA stands for?", "o": ["Deoxyribonucleic Acid","Dynamic Nucleic","Daily Nitrogen","None"], "a": 0},
    {"q": "Who painted Mona Lisa?", "o": ["Van Gogh","Michelangelo","Leonardo da Vinci","Raphael"], "a": 2},
    {"q": "Oxygen symbol?", "o": ["O","O2","Ox","OX"], "a": 0},
    {"q": "50 / 5 = ?", "o": ["5","10","15","20"], "a": 1},
    {"q": "Boiling point of water?", "o": ["90°C","100°C","110°C","120°C"], "a": 1},
    {"q": "Prime number?", "o": ["4","6","7","8"], "a": 2},
    {"q": "Capital of Germany?", "o": ["Munich","Hamburg","Berlin","Cologne"], "a": 2},
    {"q": "Git is used for?", "o": ["Cooking","Version Control","Gaming","Music"], "a": 1},
    {"q": "JavaScript framework?", "o": ["Django","Flask","React","Rails"], "a": 2},
    {"q": "13 - 5 = ?", "o": ["7","8","9","10"], "a": 1},
    {"q": "Chemical formula for salt?", "o": ["NaCl","KCl","CaCl","MgCl"], "a": 0},
    {"q": "Shakespeare nationality?", "o": ["French","Spanish","English","German"], "a": 2},
    {"q": "6 * 7 = ?", "o": ["42","40","44","45"], "a": 0},
    {"q": "Photosynthesis needs?", "o": ["Water","Light","CO2","All"], "a": 3},
    {"q": "Capital of Japan?", "o": ["Osaka","Tokyo","Kyoto","Yokohama"], "a": 1},
    {"q": "20 / 4 = ?", "o": ["4","5","6","7"], "a": 1},
    {"q": "Gravity discovered by?", "o": ["Einstein","Newton","Galileo","Kepler"], "a": 1},
    {"q": "Smallest country?", "o": ["Monaco","Liechtenstein","Vatican City","Malta"], "a": 2},
    {"q": "12 * 3 = ?", "o": ["36","40","32","38"], "a": 0},
    {"q": "Periodic table symbol Au?", "o": ["Silver","Gold","Aluminum","Argon"], "a": 1},
    {"q": "15 + 15 = ?", "o": ["25","30","35","40"], "a": 1},
    {"q": "Python version?", "o": ["2.0","3.0","4.0","5.0"], "a": 1},
    {"q": "Machine Learning?", "o": ["Cooking robot","AI subset","Video game","TV show"], "a": 1},
    {"q": "99 / 9 = ?", "o": ["10","11","9","12"], "a": 1},
    {"q": "HTTP is?", "o": ["Protocol","Language","Database","Browser"], "a": 0},
    {"q": "Famous physicist?", "o": ["Darwin","Tesla","Curie","All"], "a": 3},
    {"q": "Evaporation is?", "o": ["Melting","Freezing","Liquid to gas","Gas to liquid"], "a": 2},
    {"q": "14 * 2 = ?", "o": ["28","24","32","26"], "a": 0},
    {"q": "C++ is?", "o": ["Language","IDE","Framework","Library"], "a": 0},
    {"q": "Speed of light?", "o": ["300,000 km/s","200,000 km/s","400,000 km/s","100,000 km/s"], "a": 0},
    {"q": "Triangle angles sum?", "o": ["90°","180°","270°","360°"], "a": 1},
    {"q": "88 / 8 = ?", "o": ["10","11","12","9"], "a": 1},
    {"q": "Capital of France is?", "o": ["Lyon","Marseille","Paris","Nice"], "a": 2},
    {"q": "Mitochondria is?", "o": ["Cell wall","Nucleus","Power house of cell","Cell membrane"], "a": 2},
    {"q": "11 * 6 = ?", "o": ["60","64","66","68"], "a": 2},
    {"q": "Database SQL?", "o": ["Secure Query Language","Structured Query Language","Simple Query Language","None"], "a": 1},
    {"q": "API stands for?", "o": ["Application Programming Interface","Application Process Interface","All Programming Interface","None"], "a": 0},
    {"q": "21 + 9 = ?", "o": ["28","29","30","31"], "a": 2},
    {"q": "Eclipse is?", "o": ["IDE","Browser","Server","OS"], "a": 0},
    {"q": "Climate change cause?", "o": ["Animals","Greenhouse gases","Sun","Volcanoes"], "a": 1},
    {"q": "19 * 2 = ?", "o": ["36","38","40","42"], "a": 1},
    {"q": "Bootstrap is?", "o": ["Framework","Language","IDE","Database"], "a": 0},
    {"q": "Virus needs?", "o": ["Food","Air","Host cell","Water"], "a": 2},
    {"q": "17 + 8 = ?", "o": ["24","25","26","27"], "a": 1},
    {"q": "Docker is?", "o": ["Animal","Containerization","Database","OS"], "a": 1},
    {"q": "Gravity force?", "o": ["Pushes","Pulls","Static","Magnetic"], "a": 1},
    {"q": "45 / 3 = ?", "o": ["14","15","16","17"], "a": 1},
    {"q": "Big O notation is?", "o": ["Algorithm complexity","Big Omega","Big Theta","None"], "a": 0},
    {"q": "Osmosis creates?", "o": ["Movements","Pressure","Solutions","All"], "a": 3},
    {"q": "32 - 16 = ?", "o": ["14","15","16","17"], "a": 2},
    {"q": "REST API uses?", "o": ["RPC","HTTP methods","SOAP","All"], "a": 1},
    {"q": "Symbiosis means?", "o": ["Fight","Live together","Compete","Flee"], "a": 1},
    {"q": "7 * 9 = ?", "o": ["60","61","63","65"], "a": 2},
    {"q": "Cybersecurity includes?", "o": ["Encryption","Firewall","Passwords","All"], "a": 3},
    {"q": "Mitosis creates?", "o": ["1 cell","2 cells","3 cells","4 cells"], "a": 1},
    {"q": "64 / 8 = ?", "o": ["7","8","9","10"], "a": 1},
    {"q": "JSON is?", "o": ["Language","Data format","Database","Browser"], "a": 1},
    {"q": "Ecosystem has?", "o": ["Plants only","Animals only","Living and non-living","Rocks"], "a": 2},
    {"q": "23 * 3 = ?", "o": ["68","69","70","71"], "a": 1},
]

class GameState(Enum):
    LOGIN = 0
    SIGNUP = 1
    MENU = 2
    LEADERBOARD = 3
    LEVEL_SELECT = 4
    PLAYING = 5
    FINISHED = 6
    CHAT = 7

class Notification:
    def __init__(self, message, duration=3000, msg_type="info"):
        self.message = message
        self.duration = duration
        self.timer = duration
        self.msg_type = msg_type  # info, success, error, warning
        self.colors = {
            "info": LIGHT_BLUE,
            "success": GREEN,
            "error": RED,
            "warning": YELLOW
        }
    
    def update(self, delta_time):
        self.timer -= delta_time
        return self.timer > 0
    
    def draw(self, surface, x, y):
        color = self.colors.get(self.msg_type, LIGHT_BLUE)
        text_surface = font_small.render(self.message, True, WHITE)
        bg_rect = text_surface.get_rect(topleft=(x, y))
        bg_rect.inflate_ip(20, 10)
        pygame.draw.rect(surface, color, bg_rect)
        pygame.draw.rect(surface, WHITE, bg_rect, 2)
        surface.blit(text_surface, (x + 10, y + 5))

class Button:
    def __init__(self, x, y, width, height, text, color, text_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hover = False
        
    def draw(self, surface):
        col = tuple(min(c + 30, 255) for c in self.color) if self.hover else self.color
        pygame.draw.rect(surface, col, self.rect, border_radius=10)
        pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=10)
        text_surface = font_button.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)
        
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
    
    def update(self, pos):
        self.hover = self.rect.collidepoint(pos)

class InputBox:
    def __init__(self, x, y, width, height, placeholder="", is_password=False, allow_numbers=True):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = ""
        self.placeholder = placeholder
        self.active = False
        self.is_password = is_password
        self.allow_numbers = allow_numbers
        self.mask_mode = "dots"  # "dots" or "numbers"
        
    def get_display_text(self):
        if not self.is_password:
            return self.text if self.text else self.placeholder
        
        if self.mask_mode == "dots":
            return "●" * len(self.text) if self.text else self.placeholder
        else:  # numbers
            return "".join(str(i % 10) for i in range(len(self.text))) if self.text else self.placeholder
    
    def draw(self, surface):
        color = LIGHT_BLUE if self.active else GRAY
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=10)
        
        display_text = self.get_display_text()
        text_color = WHITE if self.text else (150, 150, 150)
        text_surface = font_button.render(display_text, True, text_color)
        text_rect = text_surface.get_rect(topleft=(self.rect.x + 10, self.rect.y + 8))
        surface.blit(text_surface, text_rect)
        
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.is_clicked(event.pos)
        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.unicode.isdigit():
                if self.allow_numbers:
                    self.text += event.unicode
            elif event.unicode.isalpha() or event.unicode in "@.-_":
                self.text += event.unicode
            elif event.unicode == " " and self.allow_numbers:
                self.text += event.unicode
    
    def update(self, pos):
        """Update input box state based on mouse position"""
        pass  # InputBox doesn't need hover effects like buttons do

class PasswordManager:
    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    @staticmethod
    def verify_password(password, hashed):
        return PasswordManager.hash_password(password) == hashed

class QuizData:
    def __init__(self):
        self.users = {}
        self.current_user = None
        self.load_data()
        
    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r') as f:
                    self.users = json.load(f)
            except:
                self.users = {}
    
    def save_data(self):
        with open(DATA_FILE, 'w') as f:
            json.dump(self.users, f, indent=2)
    
    def signup(self, email, password):
        if email.strip() == "" or password.strip() == "":
            return False, "Email and password required"
        if email in self.users:
            return False, "Email already registered"
        
        self.users[email] = {
            "password": PasswordManager.hash_password(password),
            "scores": {},
            "best_score": 0,
            "date_joined": str(datetime.now())
        }
        self.current_user = email
        self.save_data()
        return True, "Account created successfully"
    
    def login(self, email, password):
        if email not in self.users:
            return False, "Email not found"
        
        if not PasswordManager.verify_password(password, self.users[email]["password"]):
            return False, "Wrong password"
        
        self.current_user = email
        return True, "Login successful"
    
    def signin(self, username):
        if username.strip() == "":
            return False
        self.current_user = username
        if username not in self.users:
            self.users[username] = {
                "scores": {},
                "best_score": 0,
                "date_joined": str(datetime.now())
            }
        self.save_data()
        return True
    
    def save_score(self, level, score, percentage):
        if self.current_user:
            if "scores" not in self.users[self.current_user]:
                self.users[self.current_user]["scores"] = {}
            self.users[self.current_user]["scores"][str(level)] = {
                "score": score,
                "percentage": percentage,
                "date": str(datetime.now())
            }
            if score > self.users[self.current_user].get("best_score", 0):
                self.users[self.current_user]["best_score"] = score
            self.save_data()
    
    def get_leaderboard(self):
        leaderboard = []
        for username, data in self.users.items():
            leaderboard.append({
                "username": username,
                "best_score": data.get("best_score", 0)
            })
        return sorted(leaderboard, key=lambda x: x["best_score"], reverse=True)
    
    def send_message(self, sender, recipient, message):
        if not self.current_user:
            return False, "Must be logged in"
        if message.strip() == "":
            return False, "Message cannot be empty"
        if recipient not in self.users:
            return False, "Recipient not found"
        
        if "messages" not in self.users[recipient]:
            self.users[recipient]["messages"] = []
        
        self.users[recipient]["messages"].append({
            "from": sender,
            "text": message,
            "date": str(datetime.now()),
            "read": False
        })
        self.save_data()
        return True, "Message sent successfully"
    
    def get_messages(self):
        if not self.current_user:
            return []
        if "messages" not in self.users[self.current_user]:
            self.users[self.current_user]["messages"] = []
        return self.users[self.current_user]["messages"]
    
    def mark_messages_read(self):
        if self.current_user and "messages" in self.users[self.current_user]:
            for msg in self.users[self.current_user]["messages"]:
                msg["read"] = True
            self.save_data()
    
    def add_admin_message(self, message):
        if "admin_messages" not in self.users:
            self.users["admin_messages"] = []
        self.users["admin_messages"].append({
            "text": message,
            "date": str(datetime.now())
        })
        self.save_data()
    
    def get_admin_messages(self, limit=5):
        if "admin_messages" not in self.users:
            return []
        return self.users["admin_messages"][-limit:]
    
    def update_activity(self, action):
        if self.current_user:
            if "activity" not in self.users[self.current_user]:
                self.users[self.current_user]["activity"] = []
            self.users[self.current_user]["activity"].append({
                "action": action,
                "date": str(datetime.now())
            })
            self.save_data()
    
    def get_active_users(self):
        active = []
        for email, data in self.users.items():
            if email != "admin_messages":
                if "activity" in data and data["activity"]:
                    last_action = data["activity"][-1]
                    active.append({
                        "username": email.split("@")[0],
                        "email": email,
                        "last_action": last_action["action"],
                        "last_seen": last_action["date"]
                    })
        return active

class Quiz:
    def __init__(self):
        self.state = GameState.LOGIN
        self.data = QuizData()
        self.current_level = 1
        self.current_question = 0
        self.score = 0
        self.answer_selected = None
        self.answer_timer = 0
        self.buttons = []
        self.email_box = InputBox(300, 250, 400, 50, "Email", is_password=False, allow_numbers=False)
        self.password_box = InputBox(300, 350, 400, 50, "Password", is_password=True, allow_numbers=False)
        self.auth_message = ""
        self.auth_message_timer = 0
        self.notifications = []
        self.chat_message_box = InputBox(50, 600, 700, 40, "Type message...", allow_numbers=True)
        self.chat_recipient_box = InputBox(50, 550, 700, 40, "Recipient email...", allow_numbers=False)
        self.scroll_offset = 0
        
    def get_level_questions(self, level):
        start = (level - 1) * 10
        end = start + 10
        return questions[start:end]
    
    def start_level(self, level):
        self.state = GameState.PLAYING
        self.current_level = level
        self.current_question = 0
        self.score = 0
        self.answer_selected = None
        self.create_buttons()
    
    def create_buttons(self):
        self.buttons = []
        level_questions = self.get_level_questions(self.current_level)
        q = level_questions[self.current_question]
        button_y = 300
        button_height = 60
        button_width = 800
        button_x = (SCREEN_WIDTH - button_width) // 2
        
        for i, option in enumerate(q["o"]):
            btn = Button(button_x, button_y + i * 80, button_width, button_height, 
                        f"{chr(65+i)}) {option}", LIGHT_BLUE, WHITE)
            self.buttons.append(btn)
    
    def handle_answer(self, button_index):
        if self.answer_selected is None:
            self.answer_selected = button_index
            level_questions = self.get_level_questions(self.current_level)
            q = level_questions[self.current_question]
            if button_index == q["a"]:
                self.score += 1
            self.answer_timer = 120
    
    def next_question(self):
        self.current_question += 1
        self.answer_selected = None
        
        level_questions = self.get_level_questions(self.current_level)
        if self.current_question >= len(level_questions):
            self.state = GameState.FINISHED
        else:
            self.create_buttons()
    
    def draw_signin_screen(self):
        screen.fill(DARK_GRAY)
        title = font_title.render("⚡ LOGIN ⚡", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 80))
        screen.blit(title, title_rect)
        
        email_label = font_button.render("Email:", True, WHITE)
        screen.blit(email_label, (250, 230))
        self.email_box.draw(screen)
        
        password_label = font_button.render("Password:", True, WHITE)
        screen.blit(password_label, (250, 330))
        self.password_box.draw(screen)
        
        # Password toggle buttons
        toggle_dots_btn = Button(720, 350, 80, 25, "●●●", LIGHT_BLUE, WHITE)
        toggle_nums_btn = Button(810, 350, 80, 25, "123", LIGHT_BLUE, WHITE)
        toggle_dots_btn.draw(screen)
        toggle_nums_btn.draw(screen)
        
        login_btn = Button(300, 450, 400, 70, "LOGIN", GREEN, WHITE)
        signup_btn = Button(300, 540, 400, 70, "CREATE ACCOUNT", BLUE, WHITE)
        login_btn.draw(screen)
        signup_btn.draw(screen)
        
        if self.auth_message:
            msg = font_small.render(self.auth_message, True, YELLOW if "successful" in self.auth_message else RED)
            msg_rect = msg.get_rect(center=(SCREEN_WIDTH//2, 420))
            screen.blit(msg, msg_rect)
        
        return login_btn, signup_btn, toggle_dots_btn, toggle_nums_btn
    
    def draw_signup_screen(self):
        screen.fill(DARK_GRAY)
        title = font_title.render("⚡ CREATE ACCOUNT ⚡", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 80))
        screen.blit(title, title_rect)
        
        email_label = font_button.render("Email:", True, WHITE)
        screen.blit(email_label, (250, 180))
        self.email_box.draw(screen)
        
        password_label = font_button.render("Password:", True, WHITE)
        screen.blit(password_label, (250, 280))
        self.password_box.draw(screen)
        
        # Password toggle buttons
        toggle_dots_btn = Button(720, 300, 80, 25, "●●●", LIGHT_BLUE, WHITE)
        toggle_nums_btn = Button(810, 300, 80, 25, "123", LIGHT_BLUE, WHITE)
        toggle_dots_btn.draw(screen)
        toggle_nums_btn.draw(screen)
        
        signup_btn = Button(300, 400, 400, 70, "SIGNUP", GREEN, WHITE)
        back_btn = Button(300, 490, 400, 70, "BACK", RED, WHITE)
        signup_btn.draw(screen)
        back_btn.draw(screen)
        
        if self.auth_message:
            msg = font_small.render(self.auth_message, True, YELLOW if "successfully" in self.auth_message else RED)
            msg_rect = msg.get_rect(center=(SCREEN_WIDTH//2, 580))
            screen.blit(msg, msg_rect)
        
        return signup_btn, back_btn, toggle_dots_btn, toggle_nums_btn
    
    def draw_menu(self):
        screen.fill(DARK_GRAY)
        title = font_title.render("⚡ QUIZ MENU ⚡", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 50))
        screen.blit(title, title_rect)
        
        username_text = font_button.render(f"Welcome, {self.data.current_user}!", True, WHITE)
        username_rect = username_text.get_rect(center=(SCREEN_WIDTH//2, 110))
        screen.blit(username_text, username_rect)
        
        unread = len([m for m in self.data.get_messages() if not m.get("read", False)])
        chat_label = f"MESSAGES ({unread})" if unread > 0 else "MESSAGES"
        
        play_btn = Button(300, 180, 400, 50, "PLAY QUIZ", GREEN, WHITE)
        leaderboard_btn = Button(300, 260, 400, 50, "LEADERBOARD", BLUE, WHITE)
        chat_btn = Button(300, 340, 400, 50, chat_label, LIGHT_BLUE, WHITE)
        activity_btn = Button(300, 420, 400, 50, "ACTIVITY", YELLOW, WHITE)
        logout_btn = Button(300, 500, 400, 50, "LOGOUT", RED, WHITE)
        
        play_btn.draw(screen)
        leaderboard_btn.draw(screen)
        chat_btn.draw(screen)
        activity_btn.draw(screen)
        logout_btn.draw(screen)
        
        return play_btn, leaderboard_btn, chat_btn, activity_btn, logout_btn
    
    def draw_level_select(self):
        screen.fill(DARK_GRAY)
        title = font_title.render("SELECT LEVEL", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 50))
        screen.blit(title, title_rect)
        
        buttons = []
        for level in range(1, 11):
            x = 100 + (level - 1) % 5 * 180
            y = 150 + (level - 1) // 5 * 150
            btn = Button(x, y, 160, 80, f"LEVEL {level}", LIGHT_BLUE, WHITE)
            btn.draw(screen)
            buttons.append((btn, level))
        
        back_btn = Button(350, 580, 300, 70, "BACK", RED, WHITE)
        back_btn.draw(screen)
        
        return buttons, back_btn
    
    def draw_playing_screen(self):
        screen.fill(DARK_GRAY)
        
        progress_text = font_score.render(f"Level {self.current_level} - Q{self.current_question + 1}/10", True, YELLOW)
        screen.blit(progress_text, (50, 30))
        
        level_questions = self.get_level_questions(self.current_level)
        q = level_questions[self.current_question]
        question_text = font_question.render(q["q"], True, WHITE)
        question_rect = question_text.get_rect(center=(SCREEN_WIDTH//2, 120))
        screen.blit(question_text, question_rect)
        
        bar_width = (self.current_question + 1) / 10 * (SCREEN_WIDTH - 100)
        pygame.draw.rect(screen, GREEN, (50, 200, bar_width, 20))
        pygame.draw.rect(screen, WHITE, (50, 200, SCREEN_WIDTH - 100, 20), 2)
        
        for i, btn in enumerate(self.buttons):
            btn.draw(screen)
            
            if self.answer_selected is not None:
                if i == level_questions[self.current_question]["a"]:
                    pygame.draw.rect(screen, GREEN, btn.rect, 4, border_radius=10)
                elif i == self.answer_selected and i != level_questions[self.current_question]["a"]:
                    pygame.draw.rect(screen, RED, btn.rect, 4, border_radius=10)
        
        if self.answer_selected is not None:
            q = level_questions[self.current_question]
            if self.answer_selected == q["a"]:
                feedback = font_button.render("✔ Correct!", True, GREEN)
            else:
                feedback = font_button.render("✘ Wrong!", True, RED)
            feedback_rect = feedback.get_rect(center=(SCREEN_WIDTH//2, 650))
            screen.blit(feedback, feedback_rect)
    
    def draw_finished_screen(self):
        screen.fill(DARK_GRAY)
        
        game_over = font_title.render("🎮 LEVEL COMPLETE! 🎮", True, YELLOW)
        game_over_rect = game_over.get_rect(center=(SCREEN_WIDTH//2, 100))
        screen.blit(game_over, game_over_rect)
        
        percentage = (self.score / 10) * 100
        score_text = font_question.render(f"Score: {self.score}/10", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, 200))
        screen.blit(score_text, score_rect)
        
        percent_text = font_question.render(f"Percentage: {percentage:.2f}%", True, WHITE)
        percent_rect = percent_text.get_rect(center=(SCREEN_WIDTH//2, 280))
        screen.blit(percent_text, percent_rect)
        
        if percentage == 100:
            result = "🏆 Perfect Score! Amazing! 🏆"
            color = GREEN
        elif percentage >= 80:
            result = "✨ Excellent! ✨"
            color = GREEN
        elif percentage >= 60:
            result = "Good Job! 👍"
            color = YELLOW
        else:
            result = "Keep practicing! 💪"
            color = YELLOW
        
        result_text = font_button.render(result, True, color)
        result_rect = result_text.get_rect(center=(SCREEN_WIDTH//2, 380))
        screen.blit(result_text, result_rect)
        
        self.data.save_score(self.current_level, self.score, percentage)
        
        next_btn = Button(200, 500, 250, 70, "NEXT LEVEL", GREEN, WHITE)
        menu_btn = Button(550, 500, 250, 70, "MENU", BLUE, WHITE)
        
        next_btn.draw(screen)
        menu_btn.draw(screen)
        
        return next_btn, menu_btn
    
    def draw_leaderboard(self):
        screen.fill(DARK_GRAY)
        title = font_title.render("🏆 LEADERBOARD 🏆", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 40))
        screen.blit(title, title_rect)
        
        leaderboard = self.data.get_leaderboard()
        y = 120
        for idx, entry in enumerate(leaderboard[:10]):
            rank_text = font_button.render(f"#{idx+1}", True, YELLOW)
            name_text = font_button.render(entry["username"], True, WHITE)
            score_text = font_button.render(f"Score: {entry['best_score']}", True, GREEN)
            
            screen.blit(rank_text, (50, y))
            screen.blit(name_text, (150, y))
            screen.blit(score_text, (600, y))
            y += 50
        
        back_btn = Button(350, 620, 300, 70, "BACK", RED, WHITE)
        back_btn.draw(screen)
        return back_btn
    
    def draw_chat_screen(self):
        screen.fill(DARK_GRAY)
        title = font_title.render("💬 MESSAGES", True, LIGHT_BLUE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 20))
        screen.blit(title, title_rect)
        
        messages = self.data.get_messages()
        y = 80
        for msg in messages[-8:]:
            sender = msg.get("from", "Unknown")
            text = msg.get("text", "")
            status = "✓" if msg.get("read", False) else "●"
            
            msg_text = font_small.render(f"{status} {sender}: {text[:50]}", True, WHITE)
            screen.blit(msg_text, (50, y))
            y += 40
        
        # Chat input
        pygame.draw.rect(screen, GRAY, (40, 540, 920, 140))
        pygame.draw.rect(screen, WHITE, (40, 540, 920, 140), 2)
        
        recipient_label = font_small.render("To:", True, WHITE)
        screen.blit(recipient_label, (50, 545))
        self.chat_recipient_box.draw(screen)
        self.chat_recipient_box.update(pygame.mouse.get_pos())
        
        message_label = font_small.render("Message:", True, WHITE)
        screen.blit(message_label, (50, 595))
        self.chat_message_box.draw(screen)
        self.chat_message_box.update(pygame.mouse.get_pos())
        
        send_btn = Button(760, 545, 200, 140, "SEND", GREEN, WHITE)
        back_btn = Button(50, 660, 920, 40, "BACK", RED, WHITE)
        
        send_btn.draw(screen)
        back_btn.draw(screen)
        
        return send_btn, back_btn
    
    def draw_activity_screen(self):
        screen.fill(DARK_GRAY)
        title = font_title.render("📊 PLAYER ACTIVITY", True, LIGHT_BLUE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 20))
        screen.blit(title, title_rect)
        
        active_users = self.data.get_active_users()
        admin_msgs = self.data.get_admin_messages(3)
        
        y = 80
        screen.blit(font_question.render("Active Players:", True, YELLOW), (50, y))
        y += 50
        
        for user in active_users[:8]:
            user_text = font_small.render(
                f"👤 {user['username']} - {user['last_action']}", 
                True, GREEN
            )
            screen.blit(user_text, (70, y))
            y += 35
        
        y += 30
        screen.blit(font_question.render("Announcements:", True, YELLOW), (50, y))
        y += 50
        
        for msg in admin_msgs:
            msg_text = font_small.render(f"📢 {msg['text']}", True, LIGHT_BLUE)
            screen.blit(msg_text, (70, y))
            y += 35
        
        back_btn = Button(350, 620, 300, 70, "BACK", RED, WHITE)
        back_btn.draw(screen)
        return back_btn
    
    def add_notification(self, message, msg_type="info"):
        self.notifications.append(Notification(message, 3000, msg_type))
    
    def update_notifications(self, delta_time):
        self.notifications = [n for n in self.notifications if n.update(delta_time)]
    
    def draw_notifications(self):
        for i, notif in enumerate(self.notifications):
            notif.draw(screen, 20, 20 + i * 50)
    
    def update_buttons(self, mouse_pos):
        for btn in self.buttons:
            btn.update(mouse_pos)

quiz = Quiz()

running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if quiz.state == GameState.LOGIN:
            quiz.email_box.handle_event(event)
            quiz.password_box.handle_event(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                login_btn, signup_btn, toggle_dots_btn, toggle_nums_btn = quiz.draw_signin_screen()
                if login_btn.is_clicked(mouse_pos):
                    success, message = quiz.data.login(quiz.email_box.text, quiz.password_box.text)
                    if success:
                        quiz.state = GameState.MENU
                        quiz.email_box.text = ""
                        quiz.password_box.text = ""
                        quiz.auth_message = ""
                    else:
                        quiz.auth_message = message
                elif signup_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.SIGNUP
                    quiz.email_box.text = ""
                    quiz.password_box.text = ""
                    quiz.auth_message = ""
                elif toggle_dots_btn.is_clicked(mouse_pos):
                    quiz.password_box.mask_mode = "dots"
                elif toggle_nums_btn.is_clicked(mouse_pos):
                    quiz.password_box.mask_mode = "numbers"
        
        elif quiz.state == GameState.SIGNUP:
            quiz.email_box.handle_event(event)
            quiz.password_box.handle_event(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                signup_btn, back_btn, toggle_dots_btn, toggle_nums_btn = quiz.draw_signup_screen()
                if signup_btn.is_clicked(mouse_pos):
                    success, message = quiz.data.signup(quiz.email_box.text, quiz.password_box.text)
                    if success:
                        quiz.state = GameState.MENU
                        quiz.email_box.text = ""
                        quiz.password_box.text = ""
                        quiz.auth_message = ""
                    else:
                        quiz.auth_message = message
                elif back_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.LOGIN
                    quiz.email_box.text = ""
                    quiz.password_box.text = ""
                    quiz.auth_message = ""
                elif toggle_dots_btn.is_clicked(mouse_pos):
                    quiz.password_box.mask_mode = "dots"
                elif toggle_nums_btn.is_clicked(mouse_pos):
                    quiz.password_box.mask_mode = "numbers"
        
        elif quiz.state == GameState.MENU:
            if event.type == pygame.MOUSEBUTTONDOWN:
                play_btn, leaderboard_btn, chat_btn, activity_btn, logout_btn = quiz.draw_menu()
                if play_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.LEVEL_SELECT
                    quiz.data.update_activity("Started quiz game")
                elif leaderboard_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.LEADERBOARD
                    quiz.data.update_activity("Viewed leaderboard")
                elif chat_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.CHAT
                    quiz.data.update_activity("Opened messages")
                elif activity_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.ACTIVITY
                    quiz.data.update_activity("Viewed activity")
                elif logout_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.LOGIN
                    quiz.auth_message = ""
                    quiz.data.update_activity("Logged out")
        
        elif quiz.state == GameState.LEVEL_SELECT:
            if event.type == pygame.MOUSEBUTTONDOWN:
                buttons, back_btn = quiz.draw_level_select()
                for btn, level in buttons:
                    if btn.is_clicked(mouse_pos):
                        quiz.start_level(level)
                if back_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.MENU
        
        elif quiz.state == GameState.PLAYING:
            if event.type == pygame.MOUSEMOTION:
                quiz.update_buttons(mouse_pos)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for i, btn in enumerate(quiz.buttons):
                    if btn.is_clicked(mouse_pos):
                        quiz.handle_answer(i)
        
        elif quiz.state == GameState.FINISHED:
            if event.type == pygame.MOUSEBUTTONDOWN:
                next_btn, menu_btn = quiz.draw_finished_screen()
                if next_btn.is_clicked(mouse_pos) and quiz.current_level < 10:
                    quiz.start_level(quiz.current_level + 1)
                elif menu_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.MENU
        
        elif quiz.state == GameState.LEADERBOARD:
            if event.type == pygame.MOUSEBUTTONDOWN:
                back_btn = quiz.draw_leaderboard()
                if back_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.MENU
        
        elif quiz.state == GameState.CHAT:
            quiz.chat_recipient_box.handle_event(event)
            quiz.chat_message_box.handle_event(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                send_btn, back_btn = quiz.draw_chat_screen()
                if send_btn.is_clicked(mouse_pos):
                    recipient = quiz.chat_recipient_box.text.strip()
                    message = quiz.chat_message_box.text.strip()
                    if recipient and message:
                        success, msg = quiz.data.send_message(quiz.data.current_user, recipient, message)
                        quiz.add_notification(msg, "success" if success else "error")
                        quiz.chat_message_box.text = ""
                        quiz.chat_recipient_box.text = ""
                elif back_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.MENU
                    quiz.data.mark_messages_read()
        
        elif quiz.state == GameState.ACTIVITY:
            if event.type == pygame.MOUSEBUTTONDOWN:
                back_btn = quiz.draw_activity_screen()
                if back_btn.is_clicked(mouse_pos):
                    quiz.state = GameState.MENU
    
    if quiz.state == GameState.LOGIN:
        login_btn, signup_btn, toggle_dots_btn, toggle_nums_btn = quiz.draw_signin_screen()
        login_btn.update(mouse_pos)
        signup_btn.update(mouse_pos)
        toggle_dots_btn.update(mouse_pos)
        toggle_nums_btn.update(mouse_pos)
    elif quiz.state == GameState.SIGNUP:
        signup_btn, back_btn, toggle_dots_btn, toggle_nums_btn = quiz.draw_signup_screen()
        signup_btn.update(mouse_pos)
        back_btn.update(mouse_pos)
        toggle_dots_btn.update(mouse_pos)
        toggle_nums_btn.update(mouse_pos)
    elif quiz.state == GameState.MENU:
        play_btn, leaderboard_btn, chat_btn, activity_btn, logout_btn = quiz.draw_menu()
        play_btn.update(mouse_pos)
        leaderboard_btn.update(mouse_pos)
        chat_btn.update(mouse_pos)
        activity_btn.update(mouse_pos)
        logout_btn.update(mouse_pos)
    elif quiz.state == GameState.LEVEL_SELECT:
        buttons, back_btn = quiz.draw_level_select()
        for btn, _ in buttons:
            btn.update(mouse_pos)
        back_btn.update(mouse_pos)
    elif quiz.state == GameState.PLAYING:
        if quiz.answer_selected is not None:
            quiz.answer_timer -= 1
            if quiz.answer_timer <= 0:
                quiz.next_question()
        if quiz.state == GameState.PLAYING:
            quiz.draw_playing_screen()
    elif quiz.state == GameState.FINISHED:
        next_btn, menu_btn = quiz.draw_finished_screen()
        next_btn.update(mouse_pos)
        menu_btn.update(mouse_pos)
    elif quiz.state == GameState.LEADERBOARD:
        back_btn = quiz.draw_leaderboard()
        back_btn.update(mouse_pos)
    elif quiz.state == GameState.CHAT:
        send_btn, back_btn = quiz.draw_chat_screen()
        send_btn.update(mouse_pos)
        back_btn.update(mouse_pos)
    elif quiz.state == GameState.ACTIVITY:
        back_btn = quiz.draw_activity_screen()
        back_btn.update(mouse_pos)
    
    quiz.update_notifications(clock.get_time())
    quiz.draw_notifications()
    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
