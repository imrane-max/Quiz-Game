from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_session import Session
import json
import os
import hashlib
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

DATA_FILE = "quiz_data.json"

# 100 Questions
QUESTIONS = [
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

class QuizData:
    def __init__(self):
        self.users = {}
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
    
    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    @staticmethod
    def verify_password(password, hashed):
        return QuizData.hash_password(password) == hashed
    
    def signup(self, email, password):
        if not email.strip() or not password.strip():
            return False, "Email and password required"
        if email in self.users:
            return False, "Email already registered"
        
        self.users[email] = {
            "password": self.hash_password(password),
            "scores": {},
            "best_score": 0,
            "date_joined": str(datetime.now()),
            "messages": [],
            "activity": []
        }
        self.save_data()
        return True, "Account created successfully"
    
    def login(self, email, password):
        if email not in self.users:
            return False, "Email not found"
        
        if not self.verify_password(password, self.users[email]["password"]):
            return False, "Wrong password"
        
        return True, "Login successful"
    
    def save_score(self, email, level, score, percentage):
        if email in self.users:
            if "scores" not in self.users[email]:
                self.users[email]["scores"] = {}
            self.users[email]["scores"][str(level)] = {
                "score": score,
                "percentage": percentage,
                "date": str(datetime.now())
            }
            if score > self.users[email].get("best_score", 0):
                self.users[email]["best_score"] = score
            self.save_data()
    
    def get_leaderboard(self):
        leaderboard = []
        for email, data in self.users.items():
            leaderboard.append({
                "username": email.split("@")[0],
                "email": email,
                "best_score": data.get("best_score", 0)
            })
        return sorted(leaderboard, key=lambda x: x["best_score"], reverse=True)[:10]

quiz_data = QuizData()

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('menu'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        success, message = quiz_data.login(email, password)
        if success:
            session['user'] = email
            return jsonify({"success": True, "message": message})
        return jsonify({"success": False, "message": message})
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        data = request.get_json()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        success, message = quiz_data.signup(email, password)
        if success:
            session['user'] = email
            return jsonify({"success": True, "message": message})
        return jsonify({"success": False, "message": message})
    
    return render_template('signup.html')

@app.route('/menu')
def menu():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('menu.html', user=session['user'])

@app.route('/quiz/<int:level>')
def quiz(level):
    if 'user' not in session:
        return redirect(url_for('login'))
    if level < 1 or level > 10:
        return redirect(url_for('menu'))
    
    start = (level - 1) * 10
    end = start + 10
    level_questions = QUESTIONS[start:end]
    
    return render_template('quiz.html', level=level, questions=level_questions)

@app.route('/api/save-score', methods=['POST'])
def save_score():
    if 'user' not in session:
        return jsonify({"success": False})
    
    data = request.get_json()
    level = data.get('level')
    score = data.get('score')
    percentage = data.get('percentage')
    
    quiz_data.save_score(session['user'], level, score, percentage)
    return jsonify({"success": True})

@app.route('/leaderboard')
def leaderboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    lb = quiz_data.get_leaderboard()
    return render_template('leaderboard.html', leaderboard=lb)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
