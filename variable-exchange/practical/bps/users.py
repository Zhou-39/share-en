"""用户蓝图 - 接收注入的依赖，包含页面路由和 API 路由"""
from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for

user_bp = Blueprint('user', __name__)


def init_user_bp(db, User):
    """初始化用户蓝图 - 核心：接收注入的依赖"""
    user_bp.db = db
    user_bp.User = User
    return user_bp


# ============= 页面路由 =============

@user_bp.route('/register')
def register_page():
    """注册页面"""
    return render_template('register.html')


@user_bp.route('/login')
def login_page():
    """登录页面"""
    return render_template('login.html')


@user_bp.route('/profile')
def profile_page():
    """个人资料页面"""
    if 'user_id' not in session:
        return redirect(url_for('user.login_page'))
    return render_template('profile.html')


# ============= API 路由 =============

@user_bp.route('/api/register', methods=['POST'])
def register_api():
    """注册 API"""
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    
    if not username or not password:
        return jsonify({'success': False, 'error': '用户名和密码不能为空'}), 400
    
    User = user_bp.User
    db = user_bp.db
    
    if User.query.filter_by(username=username).first():
        return jsonify({'success': False, 'error': '用户名已存在'}), 400
    
    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    
    session['user_id'] = user.id
    session['username'] = user.username
    
    return jsonify({'success': True, 'message': '注册成功'}), 201


@user_bp.route('/api/login', methods=['POST'])
def login_api():
    """登录 API"""
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    
    if not username or not password:
        return jsonify({'success': False, 'error': '用户名和密码不能为空'}), 400
    
    User = user_bp.User
    
    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return jsonify({'success': False, 'error': '用户名或密码错误'}), 401
    
    session['user_id'] = user.id
    session['username'] = user.username
    
    return jsonify({'success': True, 'message': '登录成功'}), 200


@user_bp.route('/api/logout', methods=['POST'])
def logout_api():
    """登出 API"""
    session.clear()
    return jsonify({'success': True}), 200


@user_bp.route('/api/me')
def me_api():
    """获取当前用户 API"""
    if 'user_id' not in session:
        return jsonify({'logged_in': False}), 401
    
    User = user_bp.User
    user = User.query.get(session['user_id'])
    
    if not user:
        session.clear()
        return jsonify({'logged_in': False}), 404
    
    return jsonify({
        'logged_in': True,
        'user': {
            'id': user.id,
            'username': user.username,
            'created_at': user.created_at.isoformat()
        }
    })
