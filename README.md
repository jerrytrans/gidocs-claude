# GIDocs for Claude / GIDocs trong Claude

[Tiếng Việt](#tiếng-việt) · [English](#english)

---

## Tiếng Việt

Kết nối [GIDocs](https://gidocs.app) với Claude để tra cứu văn bản pháp luật Việt Nam đã xuất bản: tìm theo từ khóa hoặc số hiệu, đọc nguyên văn từng Điều, kiểm tra hiệu lực và văn bản sửa đổi, thay thế, hướng dẫn. Miễn phí, chỉ đọc, không cần tài khoản GIDocs.

### Cách dùng

**claude.ai / ứng dụng Claude** — mở *Customize → Connectors*, chọn GIDocs nếu có trong danh mục; nếu chưa có, chọn *Add custom connector* và dán:

```
https://gidocs.app/mcp
```

**Claude Code** — cài plugin (cổng kết nối + kỹ năng tra cứu luật):

```
/plugin marketplace add jerrytrans/gidocs-claude
/plugin install gidocs@gidocs
```

hoặc chỉ thêm cổng kết nối:

```
claude mcp add --transport http gidocs https://gidocs.app/mcp
```

### Công cụ

| Công cụ | Chức năng |
|---|---|
| `tim_van_ban` | Tìm văn bản theo từ khóa hoặc số hiệu, không bắt buộc gõ dấu |
| `doc_van_ban` | Thông tin, hiệu lực, danh sách Điều, văn bản tác động |
| `doc_dieu` | Nguyên văn một Điều kèm hiệu lực của Điều |
| `kiem_tra_hieu_luc` | Kiểm tra tối đa 10 số hiệu: còn hiệu lực không, bị sửa đổi/thay thế/bãi bỏ bởi đâu |
| `van_ban_lien_quan` | Văn bản căn cứ, hướng dẫn, sửa đổi, thay thế, bãi bỏ — cả hai chiều |

Hỏi bằng tiếng Việt hoặc tiếng Anh. Văn bản gốc là tiếng Việt; bản dịch tiếng Anh do Claude tạo không phải bản dịch chính thức, trừ khi được ghi rõ.

### Quyền riêng tư

Cổng chỉ trả dữ liệu công khai. GIDocs không lưu câu hỏi, từ khóa hay tham số gửi qua cổng. Chi tiết: <https://gidocs.app/claude#quyen-rieng-tu>.

### Hỗ trợ

Email: <hotro@gidocs.app> · <https://gidocs.app/lien-he>

*Thông tin tham khảo, không thay thế ý kiến luật sư.*

---

## English

Connect [GIDocs](https://gidocs.app) to Claude to look up published Vietnamese legal documents: search by keyword or document number, read the original text of each Article (Điều), and check validity status plus amending, replacing and implementing documents. Free, read-only, no GIDocs account needed.

### Setup

**claude.ai / Claude apps** — open *Customize → Connectors* and pick GIDocs if it is listed; otherwise choose *Add custom connector* and paste:

```
https://gidocs.app/mcp
```

**Claude Code** — install the plugin (connector + Vietnamese-law lookup skill):

```
/plugin marketplace add jerrytrans/gidocs-claude
/plugin install gidocs@gidocs
```

or add only the connector:

```
claude mcp add --transport http gidocs https://gidocs.app/mcp
```

### Tools

| Tool | What it does |
|---|---|
| `tim_van_ban` | Search documents by keyword or number; diacritics optional |
| `doc_van_ban` | Metadata, validity, list of Articles, affecting documents |
| `doc_dieu` | Original text of one Article with its own status |
| `kiem_tra_hieu_luc` | Check up to 10 numbers: in force or not, amended/replaced/repealed by what |
| `van_ban_lien_quan` | Legal basis, implementing, amending, replacing, repealing documents — both directions |

Ask in Vietnamese or English. Source texts are Vietnamese; English renderings produced by Claude are unofficial unless explicitly labelled otherwise.

### Privacy

The connector returns public data only. GIDocs does not store questions, search terms or tool arguments sent through it. Details: <https://gidocs.app/claude#quyen-rieng-tu>.

### Support

Email: <hotro@gidocs.app> · <https://gidocs.app/lien-he> · Issues: <https://github.com/jerrytrans/gidocs-claude/issues>

*For reference only, not a substitute for legal advice.*

## License

MIT
