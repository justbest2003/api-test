# API Test Project

โปรเจกต์นี้เป็นตัวอย่างสำหรับการทดสอบ API ด้วย Python

## โครงสร้างโปรเจกต์

- `app.py` - ไฟล์หลักสำหรับรันแอปพลิเคชัน (API)
- `mockapi.py` - สำหรับ mock API หรือจำลอง API เพื่อใช้ในการทดสอบ
- `test_api.py` - ไฟล์สำหรับเขียน unit test หรือ integration test ของ API
- `pyproject.toml` - ไฟล์กำหนด dependencies และการตั้งค่าของโปรเจกต์
- `uv.lock` - ไฟล์ lock dependencies

## วิธีการใช้งาน

1. ติดตั้ง dependencies

```bash
pip install -r requirements.txt
```
หรือถ้าใช้ poetry หรือ pipenv ให้ดูวิธีใน `pyproject.toml`

2. รันแอปพลิเคชัน

```bash
python app.py
```

3. รันทดสอบ

```bash
python -m unittest test_api.py
```
หรือ
```bash
pytest test_api.py
```

## หมายเหตุ
- สามารถปรับแต่งไฟล์ `mockapi.py` เพื่อจำลอง API ตามที่ต้องการ
- ทดสอบ API ได้โดยใช้ไฟล์ `test_api.py`

---

