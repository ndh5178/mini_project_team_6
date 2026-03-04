import jwt
from functools import wraps
from flask import redirect, session, make_response

from flask import Flask, render_template, request,jsonify
from pymongo import MongoClient
from datetime import datetime, timedelta

app = Flask(__name__)
SECRET_KEY = "super_secret_key"

client = MongoClient('mongodb://localhost:27017/')
db = client.dbjungle

# ######################################################
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.cookies.get('token')
 
        if not token:
            return redirect('/login')

        try:
            decoded = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            return redirect('/login')
        except jwt.InvalidTokenError:
            return redirect('/login')

        return f(decoded, *args, **kwargs)

    return decorated



@app.route('/')
<<<<<<< Updated upstream
@token_required
def home(decoded):
    return render_template('index.html', name=decoded['username'])
=======
<<<<<<< Updated upstream
def home():
    return render_template('index.html', name='김준혁')
=======
# @token_required
def home(decoded):
    return render_template('index.html')
>>>>>>> Stashed changes
>>>>>>> Stashed changes

@app.route('/vsComp')
def vsComp():
    return render_template('vsComponents.html')

@app.route('/login')
def login():
    return render_template('login.html')

<<<<<<< Updated upstream
@app.route('/makeTopic')
def topic():
    return render_template('makeTopic.html')

=======
<<<<<<< Updated upstream
>>>>>>> Stashed changes
@app.route('/login', methods=['POST'])
def login_post():
    username = request.form['username']
    password = request.form['password']
<<<<<<< Updated upstream

    user = db.user.find_one({'username': username})

    if user and user['password'] == password:

        token = jwt.encode({
            'user_id': str(user['_id']),
            'username': user['username'],
            'exp': datetime.utcnow() + timedelta(seconds=10)
        }, SECRET_KEY, algorithm='HS256')

        response = make_response(redirect('/'))
        response.set_cookie(
            'token',
            token,
            httponly=True   # 🔥 보안 핵심
        )

        return response

    return '로그인 실패'
=======
    # 여기서 실제 로그인 로직을 구현해야 합니다.
    if username == 'admin' and password == 'password':
        return '로그인 성공'
    else:
        return '로그인 실패'
=======
@app.route('/makeTopic')
def topic():
    return render_template('makeTopic.html')

# @app.route('/login', methods=['POST'])
# def login_post():
#     username = request.form['username']
#     password = request.form['password']

#     user = db.user.find_one({'username': username})

#     if user and user['password'] == password:

#         token = jwt.encode({
#             'user_id': str(user['_id']),
#             'username': user['username'],
#             'exp': datetime.utcnow() + timedelta(seconds=10)
#         }, SECRET_KEY, algorithm='HS256')

#         response = make_response(redirect('/'))
#         response.set_cookie(
#             'token',
#             token,
#             httponly=True   # 🔥 보안 핵심
#         )

#         return response

#     return '로그인 실패'
>>>>>>> Stashed changes




<<<<<<< Updated upstream
=======
>>>>>>> Stashed changes
>>>>>>> Stashed changes
    
@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/signup', methods=['POST'])
def signup_post():
    e_mail = request.form['e_mail']
    password = request.form['password']
    password_check = request.form['password_check']
    nickname = request.form['nickname']
    if password != password_check:
        return """
        <script>
            alert('비밀번호가 같지 않습니다');
            history.back();
        </script>
        """
    insert_db={
        'e_mail': e_mail,
        'password': password,
        'nickname': nickname
    }
    db.user.insert_one(insert_db)
    return """
    <script>
        alert('회원가입 완료');
        window.location.href = '/login';
    </script>
    """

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
    insert_db={
        'choice': option,
    }
    db.user.insert_one(insert_db)
    return f'투표가 저장되었습니다: {option}'
@app.route('/topic', methods=['POST'])
def create_topic():
    left_item = request.form['left_item']
    right_item = request.form['right_item']
    created_by = request.form['created_by']

    topic_doc = {
        'left_item': left_item,
        'right_item': right_item,
        'left_count': 0,
        'right_count': 0,
        'created_by': created_by,
        'created_at': datetime.utcnow()
    }

    db.topic.insert_one(topic_doc)
    return f'저장되었습니다'



if __name__ == '__main__':
    app.run('0.0.0.0', port=5000, debug=True)