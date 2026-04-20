"""主应用入口 - 演示函数参数传递模式"""
from flask import Flask
from utils.database_creator import DatabaseCreator
from bps.users import init_user_bp
import secrets

# 创建 Flask 应用
app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(16)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 初始化数据库创建器
print("正在初始化数据库...")
DBCreator = DatabaseCreator(app)

# 获取数据库对象和表模型
db = DBCreator.db
User = DBCreator.User

# 创建所有表
with app.app_context():
    db.create_all()
    print("数据库表创建完成")

# ========== 核心：用你的模式注入依赖 ==========
user_bp = init_user_bp(db, User)
app.register_blueprint(user_bp)
# ============================================

# 首页路由（放在主应用）
@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Demo - 函数参数传递模式</title>
        <style>
            body { font-family: Arial; max-width: 600px; margin: 50px auto; text-align: center; }
            h1 { color: #333; }
            .btn { display: inline-block; padding: 10px 20px; margin: 10px; 
                   background: #4CAF50; color: white; text-decoration: none; border-radius: 5px; }
            .code { background: #f4f4f4; padding: 20px; border-radius: 5px; text-align: left; }
        </style>
    </head>
    <body>
        <h1>🐍 Python 模块间变量交换 Demo</h1>
        <p>这是 <code>a.py</code> 和 <code>b.py</code> 模式的实战应用</p>
        <div>
            <a href="/register" class="btn">📝 注册</a>
            <a href="/login" class="btn">🔐 登录</a>
        </div>
        <div class="code">
            <strong>核心模式：</strong><br>
            <code>app.py</code> 把 <code>db</code> 和 <code>User</code> 传给 <code>init_user_bp()</code><br>
            <code>users.py</code> 接收依赖，无需 import app<br>
            ✅ 无循环导入 ✅ 依赖清晰 ✅ 易于测试
        </div>
    </body>
    </html>
    '''

print("\n🌐 服务已启动！访问 http://127.0.0.1:5000")
if __name__ == '__main__':
    app.run(debug=True)
