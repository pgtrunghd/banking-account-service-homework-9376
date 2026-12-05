# Banking Account Service — Bài tập 2

Spring Boot 3.5.14 / Java 17 account-service dùng PostgreSQL `banking_db` qua Docker Compose.

## Chạy ứng dụng

Yêu cầu Docker Desktop, JDK 17 và cổng 5432, 8080 còn trống.

```bash
export JAVA_HOME=$(/usr/libexec/java_home -v 17)
./gradlew bootJar
docker compose up -d --build
docker compose ps
```

Compose khởi chạy `core-db` và `account-service`. Hibernate `ddl-auto=update` tạo bảng `accounts` trong database. Kết nối JDBC dùng hostname `core-db` bên trong mạng Compose.

## REST API

Tạo tài khoản:

```http
POST http://localhost:8080/api/accounts
Content-Type: application/json
```

```json
{
  "accountNumber": "ACC002",
  "ownerName": "Nguyen Van A",
  "balance": 100000
}
```

API trả `201 Created` cùng tài khoản vừa tạo. Truy vấn theo ID trả về:

```http
GET http://localhost:8080/api/accounts/1
```

Kiểm tra các bản ghi trong PostgreSQL:

```bash
docker compose exec core-db psql -U postgres -d banking_db \
  -c "SELECT id, account_number, owner_name, balance FROM accounts;"
```

`evidence/postman-account-created.png` là ảnh Postman thực tế, hiển thị request tạo tài khoản thành công.

## Dừng ứng dụng

```bash
docker compose down
```

Volume database được giữ lại để bảo toàn dữ liệu.
