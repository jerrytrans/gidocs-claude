# Bảo mật / Security

## Tiếng Việt

Nếu phát hiện lỗ hổng bảo mật ở cổng kết nối `https://gidocs.app/mcp`, ở plugin này hoặc ở gidocs.app, vui lòng **không mở issue công khai**. Gửi email tới **hotro@gidocs.app** với tiêu đề `[Bảo mật]`, gồm:

- mô tả lỗ hổng và mức ảnh hưởng;
- các bước tái hiện (yêu cầu, tham số, kết quả);
- thông tin liên hệ nếu chúng tôi cần hỏi thêm.

Chúng tôi xác nhận đã nhận trong vòng 3 ngày làm việc và thông báo tiến độ xử lý. Vui lòng cho chúng tôi thời gian khắc phục trước khi công bố. Không thử nghiệm bằng cách làm gián đoạn dịch vụ, truy cập dữ liệu của người khác hay tấn công từ chối dịch vụ.

**Phạm vi:** cổng MCP chỉ đọc dữ liệu công khai đã xuất bản, không có đăng nhập và không nhận khóa API. Báo cáo về việc lộ dữ liệu chưa xuất bản, vượt quyền đọc, chèn lệnh vào kết quả công cụ (prompt injection) hay làm cổng chậm bất thường đều được đón nhận.

## English

If you find a security vulnerability in the `https://gidocs.app/mcp` connector, this plugin or gidocs.app, please **do not open a public issue**. Email **hotro@gidocs.app** with the subject `[Security]`, including:

- a description of the issue and its impact;
- steps to reproduce (request, arguments, result);
- how to reach you for follow-up.

We acknowledge reports within 3 business days and keep you updated on the fix. Please give us time to fix the issue before disclosing it. Do not test by disrupting the service, accessing other people's data or running denial-of-service attacks.

**Scope:** the MCP connector only reads public, published data; it has no login and accepts no API keys. Reports about exposure of unpublished data, access-control bypass, prompt injection through tool results, or abnormal slowness are all welcome.
