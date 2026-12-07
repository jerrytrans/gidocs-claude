# Đóng góp / Contributing

Cảm ơn anh/chị đã quan tâm tới GIDocs for Claude! · Thank you for helping improve GIDocs for Claude!

**[Tiếng Việt](#tiếng-việt) · [English](#english)**

---

## Tiếng Việt

### Có thể đóng góp gì?

| Việc | Cách làm |
|---|---|
| **Báo sai dữ liệu** (hiệu lực sai, thiếu văn bản sửa đổi/thay thế, sai nội dung Điều) | Mở issue theo mẫu [Báo sai dữ liệu](https://github.com/jerrytrans/gidocs-claude/issues/new?template=bao-sai-du-lieu.yml) |
| **Báo lỗi kết nối hoặc công cụ** (không kết nối được, công cụ báo lỗi, kết quả lạ) | Mở issue theo mẫu [Báo lỗi](https://github.com/jerrytrans/gidocs-claude/issues/new?template=bao-loi.yml) |
| **Đề xuất tính năng** (công cụ mới, câu hỏi Claude chưa trả lời tốt) | Mở issue theo mẫu [Đề xuất](https://github.com/jerrytrans/gidocs-claude/issues/new?template=de-xuat.yml) |
| **Cải thiện kỹ năng, tài liệu** | Gửi pull request (xem bên dưới) |
| **Lỗ hổng bảo mật** | **Không** mở issue công khai — xem [SECURITY.md](SECURITY.md) |

### Báo sai dữ liệu thế nào cho nhanh được sửa?

Ghi đủ 4 thông tin:

1. **Số hiệu văn bản** (và số Điều nếu có), ví dụ `45/2013/QH13`, Điều 5.
2. **GIDocs đang ghi gì**, kèm đường dẫn gidocs.app.
3. **Đúng ra phải là gì**.
4. **Căn cứ**: số hiệu và Điều của văn bản quy định điều đó (ví dụ "Điều 252 khoản 4 Luật 31/2024/QH15"), hoặc đường dẫn tới nguồn chính thức (vbpl.vn, congbao.chinhphu.vn, vanban.chinhphu.vn).

Người biên tập GIDocs đối chiếu với văn bản gốc trước khi sửa. Mọi thay đổi hiệu lực đều được người duyệt, không tự động.

### Gửi pull request

Repo này chỉ chứa plugin (cấu hình cổng kết nối, kỹ năng, tài liệu). Mã máy chủ MCP không nằm ở đây.

1. Fork repo, tạo nhánh mới.
2. Sửa trong `plugins/gidocs/` (kỹ năng, cấu hình) hoặc `docs/`, `README.md`.
3. Nếu sửa plugin, **tăng `version`** trong `plugins/gidocs/.claude-plugin/plugin.json` và ghi vào [CHANGELOG.md](CHANGELOG.md).
4. Kiểm tra:
   ```bash
   npx -y @anthropic-ai/claude-code plugin validate ./plugins/gidocs
   npx -y @anthropic-ai/claude-code plugin validate .
   ```
5. Gửi PR, mô tả thay đổi bằng tiếng Việt hoặc tiếng Anh.

**Quy ước:**

- Tài liệu hướng tới người dùng viết **song ngữ** (tiếng Việt trước, tiếng Anh sau).
- Kỹ năng không được bịa số hiệu, Điều, ngày tháng; mọi căn cứ phải lấy từ kết quả công cụ.
- Không đưa khóa API, mật khẩu hay dữ liệu cá nhân vào repo.

---

## English

### Ways to contribute

| What | How |
|---|---|
| **Report wrong data** (wrong validity, missing amending/replacing documents, wrong Article text) | Open an issue with the [Data error](https://github.com/jerrytrans/gidocs-claude/issues/new?template=bao-sai-du-lieu.yml) template |
| **Report a connector or tool bug** (cannot connect, tool errors, odd results) | Open an issue with the [Bug report](https://github.com/jerrytrans/gidocs-claude/issues/new?template=bao-loi.yml) template |
| **Suggest a feature** (new tool, questions Claude handles poorly) | Open an issue with the [Feature request](https://github.com/jerrytrans/gidocs-claude/issues/new?template=de-xuat.yml) template |
| **Improve the skill or docs** | Send a pull request (see below) |
| **Security vulnerability** | Do **not** open a public issue — see [SECURITY.md](SECURITY.md) |

### Reporting a data error so it gets fixed fast

Include four things:

1. **Document number** (and Article, if any), e.g. `45/2013/QH13`, Article 5.
2. **What GIDocs shows now**, with the gidocs.app link.
3. **What it should be.**
4. **Legal basis**: the number and Article of the document that says so (e.g. "Article 252(4), Law 31/2024/QH15"), or a link to an official source (vbpl.vn, congbao.chinhphu.vn, vanban.chinhphu.vn).

A GIDocs editor checks the original text before changing anything. Every validity change is reviewed by a person, never applied automatically.

### Pull requests

This repository holds only the plugin (connector configuration, skill, docs). The MCP server code is not here.

1. Fork the repo and create a branch.
2. Edit `plugins/gidocs/` (skill, configuration) or `docs/`, `README.md`.
3. If you change the plugin, **bump `version`** in `plugins/gidocs/.claude-plugin/plugin.json` and add an entry to [CHANGELOG.md](CHANGELOG.md).
4. Validate:
   ```bash
   npx -y @anthropic-ai/claude-code plugin validate ./plugins/gidocs
   npx -y @anthropic-ai/claude-code plugin validate .
   ```
5. Open the PR; describe it in Vietnamese or English.

**Conventions:**

- User-facing docs are **bilingual** (Vietnamese first, then English).
- The skill must never invent document numbers, Articles or dates; every citation comes from a tool result.
- Never commit API keys, passwords or personal data.

By contributing you agree that your contributions are licensed under the [MIT License](LICENSE) and that you follow the [Code of Conduct](CODE_OF_CONDUCT.md).
Khi đóng góp, anh/chị đồng ý cấp phép phần đóng góp theo [giấy phép MIT](LICENSE) và tuân thủ [Quy tắc ứng xử](CODE_OF_CONDUCT.md).
