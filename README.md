# DevOps Exercise 2 - Flask CI/CD

Ứng dụng Flask đơn giản với CI/CD pipeline sử dụng GitHub Actions và Docker.

## Yêu cầu đã hoàn thành:

1. ✅ Tạo ứng dụng Python với Flask, có route `/hello` trả về chuỗi "Hello CI/CD"
2. ✅ Viết unit test kiểm tra route `/hello` trả về đúng nội dung
3. ✅ Tạo workflow GitHub Actions tự động chạy test
4. ✅ Viết Dockerfile chạy Flask app
5. ✅ Build và run container, đảm bảo có thể truy cập app tại localhost:5000/hello

## Cách chạy ứng dụng:

### Chạy trực tiếp:

```bash
pip install -r requirements.txt
python app.py
```

### Chạy test:

```bash
pytest test_app.py -v
```

### Build và run Docker container:

```bash
docker build -t flask-app .
docker run -p 5000:5000 flask-app
```

Sau đó truy cập: http://localhost:5000/hello

## Cấu trúc project:

- `app.py`: Flask application chính
- `test_app.py`: Unit tests
- `requirements.txt`: Python dependencies
- `Dockerfile`: Docker configuration
- `.github/workflows/ci.yml`: GitHub Actions workflow
