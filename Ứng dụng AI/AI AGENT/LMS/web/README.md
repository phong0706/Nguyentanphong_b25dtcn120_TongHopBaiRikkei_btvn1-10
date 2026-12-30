# Rikkei LMS — Session Unlocker Web Studio

Giao diện web nội bộ (chạy trên `127.0.0.1`) trỏ trực tiếp tới [../api/api_client.ts](../api/api_client.ts) để:

- Xác thực & quản lý JWT **Access Token** / **Refresh Token** (lưu tạm ở `localStorage` của trình duyệt và tùy chọn đọc/ghi đồng bộ vào `../api/.env`).
- Duyệt danh sách **Course -> Session -> Lesson / Practice** và xem trạng thái khóa/hoàn thành cùng raw JSON trả về.
- Thao tác từng bước tiến độ bài học (`Study Detail`, `Open`, `Video`, `Reading`, `Quiz`, `Practice`) hoặc chạy **Unlock Session** tuần tự cho cả session (stream log theo thời gian thực, hỗ trợ dừng giữa chừng).
- Tùy chỉnh **Payload JSON** kèm preset mẫu & biến động (`{{duration}}`, `{{lessonId}}`, `{{sessionId}}`, `{{courseId}}`, `{{practiceId}}`, `{{quizId}}`), gọi thử bất kỳ endpoint nào trong 184 endpoints của `API_ENDPOINT_CATALOG`, và theo dõi toàn bộ raw request/response ở **Live Log**.

## Chạy ứng dụng

### Chế độ Production (1 cổng duy nhất `http://127.0.0.1:3456`)

```bash
cd web
npm install
npm run build
npm start
```

### Chế độ Development (Hot-reload cả frontend & backend)

```bash
cd web
npm run dev
```

- Frontend Vite: `http://127.0.0.1:5173` (proxy `/api/*` sang `127.0.0.1:3456`)
- Node API Bridge (`server/index.ts`): `http://127.0.0.1:3456`

## Ghi chú bảo mật

- Backend Express chỉ bind trên `127.0.0.1` (chỉ truy cập được từ máy cục bộ).
- Token nhập trên web chỉ lưu trong trình duyệt (`localStorage`) và **chỉ ghi ra `../api/.env` khi bạn bấm nút `Lưu vào api/.env`**.
