# GIDocs — Pháp luật Việt Nam / Vietnamese law

**Tiếng Việt:** Tra cứu hơn 168.000 văn bản pháp luật Việt Nam trên [GIDocs](https://gidocs.app) ngay trong Claude: tìm theo từ khóa hoặc số hiệu, đọc nguyên văn từng Điều, kiểm tra còn hiệu lực hay không và văn bản nào đã sửa đổi, thay thế, hướng dẫn. Câu trả lời luôn kèm số hiệu, Điều, hiệu lực và đường dẫn gidocs.app. Miễn phí, chỉ đọc, không cần tài khoản.

**English:** Look up 168,000+ Vietnamese legal documents on [GIDocs](https://gidocs.app) inside Claude: search by keyword or document number, read the original text of each Article, and check whether a document is in force and what amended, replaced or implements it. Answers always cite the document number, Article, validity status and a gidocs.app link. Free, read-only, no account needed.

## Cài đặt / Install

Claude Code:

```
/plugin install gidocs --marketplace jerrytrans/gidocs-claude
```

claude.ai: Customize → Connectors → Add custom connector → `https://gidocs.app/mcp`

## Gồm có / What's included

| Thành phần / Component | Mô tả / Description |
|---|---|
| Cổng MCP / MCP server `gidocs` | `https://gidocs.app/mcp` — 5 công cụ chỉ đọc / 5 read-only tools: `tim_van_ban`, `doc_van_ban`, `doc_dieu`, `kiem_tra_hieu_luc`, `van_ban_lien_quan` |
| Kỹ năng / Skill `tra-cuu-luat-viet-nam` | Tìm → kiểm tra hiệu lực → đọc Điều → trả lời song ngữ kèm trích dẫn / Find → check validity → read the Article → bilingual answer with citations |

## Câu hỏi mẫu / Example prompts

- *Nghị định 102/2024/NĐ-CP còn hiệu lực không? Đã bị sửa đổi bởi văn bản nào?*
- *Theo Luật Kinh doanh bất động sản 2023, doanh nghiệp phải đáp ứng điều kiện gì? Trích đúng Điều.*
- *What does Article 45 of the 2024 Land Law say? Answer in English.*
- *List the documents implementing the 2024 Land Law that are still in force.*

## Lưu ý / Notes

- Văn bản gốc là tiếng Việt; bản dịch tiếng Anh do Claude tạo là bản không chính thức trừ khi được ghi rõ. / Source texts are Vietnamese; English renderings by Claude are unofficial unless labelled otherwise.
- Hiệu lực phản ánh dữ liệu GIDocs tại thời điểm tra cứu; khi dữ liệu mâu thuẫn, kết quả có cảnh báo. / Validity reflects GIDocs data at lookup time; conflicting data is flagged with a warning.
- Thông tin tham khảo, không thay thế ý kiến luật sư. / For reference only, not a substitute for legal advice.

## Liên kết / Links

- Hướng dẫn / Guide: https://gidocs.app/claude
- Công cụ / Tool reference: https://github.com/jerrytrans/gidocs-claude/blob/main/docs/TOOLS.md
- Quyền riêng tư / Privacy: https://gidocs.app/claude#quyen-rieng-tu
- Báo sai dữ liệu / Report a data error: https://github.com/jerrytrans/gidocs-claude/issues/new?template=bao-sai-du-lieu.yml
- Hỗ trợ / Support: hotro@gidocs.app
