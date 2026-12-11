# Nhật ký thay đổi / Changelog

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo [SemVer](https://semver.org/).
Format follows Keep a Changelog; versions follow SemVer.

## [1.0.5] — 2026-12-11

### Sửa / Fixed
- Bỏ mọi tên miền, đường dẫn và email khỏi kỹ năng và README của plugin theo chính sách danh bạ; đường dẫn chỉ còn trong các trường liên kết của plugin.json và .mcp.json. / Removed all domains, links and email addresses from the plugin skill and README per directory policy; links remain only in plugin.json / .mcp.json link fields.

## [1.0.4] — 2026-12-11

### Sửa / Fixed
- Khôi phục `displayName` (bản 1.0.3 bỏ nhầm làm tên không khớp trang đăng ký danh bạ). / Restored `displayName` (removed by mistake in 1.0.3, which made the name differ from the directory listing).

## [1.0.3] — 2026-12-11

### Sửa / Fixed
- Theo kiểm tra chính sách danh bạ plugin của Claude: bỏ bước cài đặt và đường dẫn trần khỏi README và kỹ năng của plugin (liên kết chỉ dạng [chữ](đường dẫn)); bỏ 4 trường plugin.json không được nhận (displayName, documentationUrl, supportUrl, termsOfServiceUrl). Hướng dẫn cài đặt vẫn ở README chính của repo. / Per the Claude plugin directory policy check: removed install steps and bare URLs from the plugin README and skill (links only as [text](target)); removed 4 unrecognized plugin.json fields. Install instructions remain in the repository README.

## [1.0.2] — 2026-12-07

### Thêm / Added
- `server.json` và quy trình GitHub Actions đăng GIDocs lên kho MCP chính thức (`io.github.jerrytrans/gidocs`). / `server.json` + GitHub Actions workflow publishing to the official MCP Registry.
- Ảnh động minh họa từ kết quả thật của công cụ, ảnh xem trước khi chia sẻ. / Demo GIF from real tool output; social preview image.
- Hướng dẫn dùng với ứng dụng MCP khác. / Setup for other MCP clients.

### Thay đổi / Changed
- README của plugin viết lại song ngữ cho trang danh mục Claude. / Plugin README rewritten bilingually for the Claude directory page.

## [1.0.1] — 2026-12-07

### Thêm / Added
- `documentationUrl`, `supportUrl`, `termsOfServiceUrl` trong `plugin.json` cho trang danh mục. / Listing fields in `plugin.json`.
- Email hỗ trợ / Support email: hotro@gidocs.app.

## [1.0.0] — 2026-12-07

### Thêm / Added
- Cổng kết nối MCP từ xa `https://gidocs.app/mcp` với 5 công cụ chỉ đọc: `tim_van_ban`, `doc_van_ban`, `doc_dieu`, `kiem_tra_hieu_luc`, `van_ban_lien_quan`. / Remote MCP connector with 5 read-only tools.
- Kỹ năng `tra-cuu-luat-viet-nam`: tìm → kiểm tra hiệu lực → đọc Điều → trả lời song ngữ kèm trích dẫn. / Lookup skill with bilingual, cited answers.
- Marketplace `gidocs` cho Claude Code. / Claude Code marketplace.
