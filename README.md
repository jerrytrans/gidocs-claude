<p align="center">
  <img src="plugins/gidocs/.claude-plugin/icon.png" alt="GIDocs" width="96" height="96">
</p>

<h1 align="center">GIDocs for Claude · GIDocs trong Claude</h1>

<p align="center">
  Tra cứu pháp luật Việt Nam ngay trong Claude — có trích dẫn, có hiệu lực từng Điều.<br>
  Look up Vietnamese law inside Claude — with citations and per-Article validity.
</p>

<p align="center">
  <a href="https://gidocs.app/claude">Hướng dẫn / Guide</a> ·
  <a href="docs/TOOLS.md">Công cụ / Tools</a> ·
  <a href="CONTRIBUTING.md">Đóng góp / Contributing</a> ·
  <a href="https://github.com/jerrytrans/gidocs-claude/issues/new/choose">Báo lỗi / Report an issue</a>
</p>

<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue">
  <img alt="Read-only" src="https://img.shields.io/badge/tools-read--only-brightgreen">
  <img alt="Languages" src="https://img.shields.io/badge/lang-Ti%E1%BA%BFng%20Vi%E1%BB%87t%20%7C%20English-orange">
  <a href="https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.jerrytrans/gidocs"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-io.github.jerrytrans%2Fgidocs-6E1423"></a>
  <a href="https://github.com/jerrytrans/gidocs-claude/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/jerrytrans/gidocs-claude?style=social"></a>
</p>

<p align="center">
  <img src="docs/assets/minh-hoa.gif" alt="Claude dùng GIDocs: kiểm tra hiệu lực Luật Đất đai và trích nguyên văn Điều 152 / Claude using GIDocs to check validity and quote Article 152" width="720">
</p>

<p align="center"><sub>Kết quả thật từ công cụ GIDocs (07/12/2026) · Real GIDocs tool output (2026-12-07)</sub></p>

<p align="center"><b>Thấy hữu ích? Bấm ⭐ để nhiều người tìm thấy. · Find it useful? A ⭐ helps others find it.</b></p>

---

**Mục lục / Contents:** [Tiếng Việt](#tiếng-việt) · [English](#english)

---

## Tiếng Việt

### GIDocs là gì?

[GIDocs](https://gidocs.app) là thư viện văn bản pháp luật Việt Nam với hơn 168.000 văn bản đã xuất bản: luật, nghị định, thông tư, quyết định của địa phương và thủ tục hành chính. Mỗi văn bản có tình trạng hiệu lực, hiệu lực từng Điều và liên kết tới văn bản sửa đổi, thay thế, bãi bỏ, hướng dẫn.

Repo này chứa **cổng kết nối MCP** và **plugin** để Claude dùng trực tiếp thư viện đó: tìm văn bản, đọc nguyên văn Điều, kiểm tra còn hiệu lực hay không, và luôn trả lời kèm số hiệu, Điều, hiệu lực và đường dẫn gidocs.app.

- Miễn phí, không cần tài khoản GIDocs.
- Chỉ đọc: không công cụ nào ghi hay sửa dữ liệu.
- Hỏi bằng tiếng Việt hoặc tiếng Anh.

### Cài đặt

**1. claude.ai, ứng dụng Claude trên máy tính và điện thoại**

GIDocs đã được nộp vào danh mục kết nối của Claude và đang chờ duyệt. Trong lúc chờ, anh/chị thêm thủ công (cần gói Claude trả phí):

1. Mở **Customize → Connectors → Add custom connector**.
2. Đặt tên `GIDocs`, dán địa chỉ:
   ```
   https://gidocs.app/mcp
   ```
3. Bấm **Add**, rồi bật GIDocs trong menu công cụ của cuộc trò chuyện.

**2. Claude Code — cài plugin (cổng kết nối + kỹ năng tra cứu luật)**

```
/plugin marketplace add jerrytrans/gidocs-claude
/plugin install gidocs@gidocs
```

**3. Claude Code — chỉ thêm cổng kết nối**

```bash
claude mcp add --transport http gidocs https://gidocs.app/mcp
```

**4. Ứng dụng MCP khác (Cursor, VS Code, Windsurf…)**

GIDocs có trong [kho MCP chính thức](https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.jerrytrans/gidocs) với tên `io.github.jerrytrans/gidocs`. Ứng dụng nào nhận máy chủ MCP qua HTTP đều dùng được địa chỉ `https://gidocs.app/mcp`, ví dụ tệp cấu hình:

```json
{ "mcpServers": { "gidocs": { "type": "http", "url": "https://gidocs.app/mcp" } } }
```

### Công cụ

| Công cụ | Dùng để |
|---|---|
| `tim_van_ban` | Tìm văn bản theo từ khóa hoặc số hiệu, không bắt buộc gõ dấu |
| `doc_van_ban` | Xem thông tin, hiệu lực, danh sách Điều và văn bản tác động |
| `doc_dieu` | Đọc nguyên văn một Điều kèm hiệu lực của Điều đó |
| `kiem_tra_hieu_luc` | Kiểm tra tối đa 10 số hiệu: còn hiệu lực không, bị sửa đổi/thay thế/bãi bỏ bởi văn bản nào |
| `van_ban_lien_quan` | Văn bản căn cứ, hướng dẫn, sửa đổi, thay thế, bãi bỏ — cả hai chiều |

Tham số và ví dụ kết quả: xem [docs/TOOLS.md](docs/TOOLS.md).

### Câu hỏi mẫu

- *Nghị định 102/2024/NĐ-CP còn hiệu lực không? Đã bị sửa đổi bởi văn bản nào?*
- *Theo Luật Kinh doanh bất động sản 2023, doanh nghiệp kinh doanh bất động sản phải đáp ứng điều kiện gì? Trích đúng Điều.*
- *Liệt kê các văn bản hướng dẫn Luật Đất đai 2024 còn hiệu lực.*
- *Luật Đất đai 2024 quy định gì ở Điều 45? Trả lời bằng tiếng Anh.*

### Kỹ năng trong plugin

Plugin có kỹ năng [`tra-cuu-luat-viet-nam`](plugins/gidocs/skills/tra-cuu-luat-viet-nam/SKILL.md), hướng dẫn Claude làm theo quy trình: tìm văn bản → kiểm tra hiệu lực → đọc nguyên văn Điều → trả lời kèm trích dẫn. Câu trả lời luôn kết thúc bằng: *"Thông tin tham khảo, không thay thế ý kiến luật sư."*

### Giới hạn cần biết

- Văn bản gốc là **tiếng Việt**. Bản dịch tiếng Anh chỉ có ở một số ít văn bản và luôn được ghi rõ là bản chính thức hay bản tham khảo. Ngoài ra, phần tiếng Anh do Claude tự dịch là **bản dịch không chính thức**.
- Tình trạng hiệu lực phản ánh dữ liệu GIDocs tại thời điểm tra cứu và **có thể chậm cập nhật**. Khi dữ liệu mâu thuẫn, kết quả có trường `canh_bao` và Claude sẽ nói rõ là hiệu lực chưa chắc chắn.
- Đây là công cụ tra cứu, **không phải tư vấn pháp lý**.

Thấy dữ liệu sai? Vui lòng [báo sai dữ liệu](https://github.com/jerrytrans/gidocs-claude/issues/new?template=bao-sai-du-lieu.yml), mỗi báo cáo đều được người biên tập xem xét.

### Quyền riêng tư

Cổng chỉ trả dữ liệu công khai, không cần đăng nhập. GIDocs **không lưu** câu hỏi, từ khóa hay tham số gửi qua cổng và không dùng chúng để huấn luyện mô hình. Chi tiết: [gidocs.app/claude#quyen-rieng-tu](https://gidocs.app/claude#quyen-rieng-tu).

### Hỗ trợ và đóng góp

- Email: **hotro@gidocs.app**
- Báo lỗi, đề xuất: [Issues](https://github.com/jerrytrans/gidocs-claude/issues/new/choose)
- Cách đóng góp: [CONTRIBUTING.md](CONTRIBUTING.md) · Bảo mật: [SECURITY.md](SECURITY.md)

---

## English

### What is GIDocs?

[GIDocs](https://gidocs.app) is a Vietnamese legal library with more than 168,000 published documents — laws, decrees, circulars, provincial decisions and administrative procedures — each with validity status, per-Article validity and links to the documents that amend, replace, repeal or implement it.

This repository holds the **MCP connector** and **plugin** that let Claude use that library directly: search documents, read the original text of an Article, check whether a document is still in force, and always answer with the document number, Article, validity status and a gidocs.app link.

- Free, no GIDocs account needed.
- Read-only: no tool writes or changes data.
- Ask in Vietnamese or English.

### Install

**1. claude.ai and the Claude desktop and mobile apps**

GIDocs has been submitted to Claude's connector directory and is awaiting review. Until it is listed, add it manually (paid Claude plan required):

1. Open **Customize → Connectors → Add custom connector**.
2. Name it `GIDocs` and paste:
   ```
   https://gidocs.app/mcp
   ```
3. Click **Add**, then enable GIDocs from the tools menu in a conversation.

**2. Claude Code — install the plugin (connector + Vietnamese-law lookup skill)**

```
/plugin marketplace add jerrytrans/gidocs-claude
/plugin install gidocs@gidocs
```

**3. Claude Code — connector only**

```bash
claude mcp add --transport http gidocs https://gidocs.app/mcp
```

**4. Other MCP clients (Cursor, VS Code, Windsurf…)**

GIDocs is listed in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.jerrytrans/gidocs) as `io.github.jerrytrans/gidocs`. Any client that supports remote HTTP MCP servers can use `https://gidocs.app/mcp`, for example:

```json
{ "mcpServers": { "gidocs": { "type": "http", "url": "https://gidocs.app/mcp" } } }
```

### Tools

| Tool | What it does |
|---|---|
| `tim_van_ban` | Search documents by keyword or number; diacritics optional |
| `doc_van_ban` | Metadata, validity, list of Articles and affecting documents |
| `doc_dieu` | Original text of one Article with its own validity |
| `kiem_tra_hieu_luc` | Check up to 10 numbers: in force or not, amended/replaced/repealed by what |
| `van_ban_lien_quan` | Legal basis, implementing, amending, replacing and repealing documents — both directions |

Parameters and sample output: see [docs/TOOLS.md](docs/TOOLS.md).

### Example prompts

- *Is Decree 102/2024/NĐ-CP still in force? Which documents amend it?*
- *Under the 2023 Real Estate Business Law, what conditions must a real estate business meet? Quote the Article.*
- *List the documents implementing the 2024 Land Law that are still in force.*
- *What does Article 45 of the 2024 Land Law say? Answer in English.*

### The skill in the plugin

The plugin ships the [`tra-cuu-luat-viet-nam`](plugins/gidocs/skills/tra-cuu-luat-viet-nam/SKILL.md) skill, which walks Claude through: find the documents → check validity → read the exact Article → answer with citations. Answers end with *"Thông tin tham khảo, không thay thế ý kiến luật sư."* (for reference only, not a substitute for legal advice).

### Limitations

- Source texts are **Vietnamese**. English translations exist for only a few documents and are always labelled official or reference; anything else Claude renders in English is an **unofficial translation**.
- Validity reflects GIDocs data at lookup time and **may lag**. When the data conflicts, results carry a `canh_bao` (warning) field and Claude says the validity is uncertain.
- This is a lookup tool, **not legal advice**.

Spotted wrong data? Please [report it](https://github.com/jerrytrans/gidocs-claude/issues/new?template=bao-sai-du-lieu.yml) — every report is reviewed by an editor.

### Privacy

The connector returns public data only and needs no login. GIDocs **does not store** the questions, search terms or tool arguments sent through it and does not use them to train models. Details: [gidocs.app/claude#quyen-rieng-tu](https://gidocs.app/claude#quyen-rieng-tu).

### Support and contributing

- Email: **hotro@gidocs.app**
- Bugs and ideas: [Issues](https://github.com/jerrytrans/gidocs-claude/issues/new/choose)
- How to contribute: [CONTRIBUTING.md](CONTRIBUTING.md) · Security: [SECURITY.md](SECURITY.md)

---

## Cấu trúc repo / Repository layout

```
.claude-plugin/marketplace.json        Marketplace "gidocs" (Claude Code)
plugins/gidocs/
  .claude-plugin/plugin.json           Plugin manifest
  .mcp.json                            Remote MCP server https://gidocs.app/mcp
  skills/tra-cuu-luat-viet-nam/        Vietnamese-law lookup skill
docs/TOOLS.md                          Tool reference / Tra cứu công cụ
.github/                               Issue & PR templates, validation workflow
```

## Giấy phép / License

[MIT](LICENSE) — áp dụng cho mã và tài liệu trong repo này / applies to the code and docs in this repository. Văn bản pháp luật không thuộc đối tượng bảo hộ quyền tác giả (Điều 15 Luật Sở hữu trí tuệ) / Vietnamese legal normative documents are not protected by copyright (Article 15, Law on Intellectual Property).

*Thông tin tham khảo, không thay thế ý kiến luật sư. · For reference only, not a substitute for legal advice.*
