"""数据库创建器 - 负责创建 db 对象和 User 模型"""
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


class DatabaseCreator:
    """创建并持有数据库对象和表模型"""
    
    def __init__(self, app):
        self.app = app
        self.db = SQLAlchemy(app)
        self._create_models()
    
    def _create_models(self):
        """创建 User 模型并挂载到 self 上"""
        db = self.db
        
        class User(db.Model):
            """用户表"""
            __tablename__ = 'users'
            
            id = db.Column(db.Integer, primary_key=True)
            username = db.Column(db.String(80), unique=True, nullable=False)
            password_hash = db.Column(db.String(200), nullable=False)
            created_at = db.Column(db.DateTime, default=datetime.utcnow)
            
            def set_password(self, password):
                self.password_hash = generate_password_hash(password)
            
            def check_password(self, password):
                return check_password_hash(self.password_hash, password)
        
        self.User = User
