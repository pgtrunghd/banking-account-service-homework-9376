# Bài 1 — Spring Boot và PostgreSQL bằng Docker Compose

Bài tập 9375: ứng dụng Spring Boot 3.5.14, Java 17, Gradle Wrapper và PostgreSQL 15. Hai service là core-db và banking-app; database tên banking_db. URL JDBC dùng hostname core-db trong mạng Compose. Mật khẩu banking_demo_password là giá trị mẫu riêng cho bài thực hành local.

## Chạy

Cài JDK 17 và mở Docker Desktop. Đảm bảo cổng 5432 và 8080 chưa bị chiếm. Nếu đang chạy bài QuickBite, tạm dừng quickbite-db; các backend QuickBite sẽ không truy cập được database trong thời gian này.

```bash
# macOS có nhiều phiên bản Java:
export JAVA_HOME=$(/usr/libexec/java_home -v 17)
./gradlew bootJar
docker compose up -d --build
docker compose ps
docker compose logs banking-app
```

Database có healthcheck; banking-app đợi PostgreSQL sẵn sàng trước khi khởi động. CommandLineRunner thực hiện SELECT current_database() để kích hoạt kết nối HikariCP và ghi log Connected to database: banking_db.

## Kiểm tra

```bash
python3 verify.py
curl -f http://localhost:8080/health/database
docker compose exec core-db psql -U postgres -d banking_db -c 'SELECT current_database();'
```

Kết quả HTTP: {"database":"banking_db","result":1}. Log có HikariPool-1 - Start completed. và Connected to database: banking_db. Bằng chứng lệnh thực tế nằm trong evidence/.

## Dừng và khôi phục bài cũ

```bash
docker compose down
docker start quickbite-db
```

Volume banking-data giữ dữ liệu sau khi dừng. Ảnh chụp Terminal thực tế do người dùng cung cấp, hiển thị HikariCP kết nối thành công và Connected to database: banking_db:

![Log khởi động banking-app](evidence/startup.png)

Lưu ý trên máy thực hiện: Nginx local đang giữ IPv4 8080, Docker nhận qua IPv6. `localhost:8080` truy cập được ứng dụng Banking; `127.0.0.1:8080` có thể đi vào Nginx. Không dừng Nginx của máy trong bài này.
