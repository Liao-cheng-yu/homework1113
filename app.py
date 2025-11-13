from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# 暫時用列表存資料（正式可改用 SQLite）
diaries = []

@app.route('/')
def index():
    """主頁：顯示所有日記"""
    return render_template('index.html', diaries=diaries)

@app.route('/add', methods=['GET', 'POST'])
def add():
    """新增日記"""
    if request.method == 'POST':
        date = request.form['date']
        weather = request.form['weather']
        mood = request.form['mood']
        content = request.form['content']

        diaries.append({
            'date': date,
            'weather': weather,
            'mood': mood,
            'content': content,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        return redirect(url_for('index'))
    
    return render_template('add.html')

if __name__ == '__main__':
    app.run(debug=True)
