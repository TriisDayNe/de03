# De03 - Quan ly nguoi dung

Ung dung hien thi danh sach va them nguoi dung.

## Cong nghe
- Python Flask
- SQLAlchemy
- PostgreSQL
- GitHub Actions

## Database
Bang user(id, name)

## Cach chay local

1. git clone https://github.com/TriisDayNe/de03.git
2. cd de03
3. python -m pip install -r requirements.txt
4. python app.py
5. Truy cap http://localhost:5000

## Cach deploy

1. Tao PostgreSQL tren Render.
2. Tao Web Service ket noi GitHub nhanh main.
3. Build Command: pip install -r requirements.txt
4. Start Command: gunicorn app:app
5. Cau hinh DATABASE_URL bang Internal Database URL.
6. Them Secret RENDER_DEPLOY_HOOK_URL tren GitHub.
7. GitHub Actions tu dong deploy khi push hoac merge vao main.

## Website
https://de03-ch5z.onrender.com

##
Push lên nhánh main:
git add .
git commit -m "Văn bản thuần túy"
git push origin main

## Version 2.0
