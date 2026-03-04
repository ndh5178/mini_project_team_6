from flask import Flask, render_template, request

from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient('mongodb://localhost:27017/')
db = client.dbjungle

# ######################################################

@app.route('/')
def home():
    return render_template('index.html', name='김준혁')

@app.route('/vsComp')
def vsComp():
    return render_template('vsComponents.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login_post():
    username = request.form['username']
    password = request.form['password']
    # 여기서 실제 로그인 로직을 구현해야 합니다.
    if username == 'admin' and password == 'password':
        return '로그인 성공'
    else:
        return '로그인 실패'
    
@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/signup', methods=['POST'])
def signup_post():
    username = request.form['username']
    password = request.form['password']
    nickname = request.form['nickname']
    # 여기서 실제 회원가입 로직을 구현해야 합니다.
    return f'회원가입 성공: {username}, {password}, {nickname}'

# ######################################################

@app.route('/get_title', methods=['GET'])
def get_title():
    title = "에라이"  # 실제로는 데이터베이스에서 제목을 가져오는 로직이 필요합니다.
    return title

@app.route('/post_title', methods=['POST'])
def post_title():
    left = request.form['left']
    right = request.form['right']
    # 여기서 실제 제목 저장 로직을 구현해야 합니다.
    return f'제목이 저장되었습니다: {left}, {right}'

@app.route('/vote', methods=['POST'])
def vote():
    option = request.form['option']
    # 여기서 실제 투표 로직을 구현해야 합니다.
    return f'투표가 저장되었습니다: {option}'

if __name__ == '__main__':
    app.run('0.0.0.0', port=5000, debug=True)