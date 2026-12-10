---
name: tra-cuu-luat-viet-nam
description: Answer questions about Vietnamese law using GIDocs — find the governing documents, quote the exact Article (Điều), check whether it is still in force and whether it was amended or replaced, and cite gidocs.app links. Use for any question about Vietnamese laws, decrees, circulars, decisions, administrative procedures or legal obligations in Vietnam, asked in Vietnamese or English (e.g. "Luật Đất đai 2024 quy định gì về…", "Is Decree 100/2019 still in force?", "thủ tục cấp sổ đỏ").
---

# Tra cứu pháp luật Việt Nam với GIDocs / Vietnamese law lookup

Use the GIDocs connector tools (`tim_van_ban`, `doc_van_ban`, `doc_dieu`, `kiem_tra_hieu_luc`, `van_ban_lien_quan`). If they are not available, tell the user to connect the GIDocs connector (see the [GIDocs guide](https://gidocs.app/claude)) and do not answer legal specifics from memory.

## Steps / Các bước

1. **Identify the documents.** If the user names a document number (e.g. `31/2024/QH15`, `100/2019/NĐ-CP`), use it directly. Otherwise search with `tim_van_ban` using Vietnamese legal terms — translate English questions first (e.g. "red book / land use right certificate" → "giấy chứng nhận quyền sử dụng đất"; "labour contract" → "hợp đồng lao động"). Try 2–3 phrasings if the first search is weak. Diacritics are optional.
2. **Check validity before relying on anything.** Call `kiem_tra_hieu_luc` on the documents you intend to use. If a document is expired or replaced, move to the replacing document. If it is partially expired or amended, call `van_ban_lien_quan` (filter `sua_doi`, `thay_the`, `bai_bo_mot_phan`) and read the amending provisions too.
3. **Read the actual text.** Use `doc_van_ban` to see the list of Articles, then `doc_dieu` for each Article you rely on. Never paraphrase a rule you have not read in this conversation.
4. **Implementing rules.** For a law, decrees and circulars often hold the practical details: use `van_ban_lien_quan` with `loai: ["huong_dan"]`.
5. **Answer.**
   - Answer in the user's language (Vietnamese or English).
   - Give the direct answer first, then the legal basis: document number, name, Article (and Clause/Point when relevant), its validity status, and the gidocs.app link returned by the tool.
   - Quote the key sentence of the Article in Vietnamese. In English answers, add an English rendering: use the translation returned with `ngon_ngu: "en"` when present and say whether it is official or a reviewed reference translation; otherwise label your rendering as an unofficial translation and keep the Vietnamese term in brackets.
   - If GIDocs has no matching document, or the status is "Chưa rõ (Unknown)", say so plainly instead of guessing.
   - If a tool result contains `canh_bao` (warning), the recorded status may be outdated: tell the user the validity is uncertain, name the documents listed in the warning and check them before concluding.
   - End with: "Thông tin tham khảo, không thay thế ý kiến luật sư." (English answers: add "For reference only, not a substitute for legal advice.")

## Answer shape / Mẫu trả lời

**Vietnamese**

> **Trả lời ngắn:** …
>
> **Căn cứ:** Điều 45 Luật Đất đai số 31/2024/QH15 (Hết hiệu lực một phần — đã được sửa đổi bởi Luật số 43/2024/QH15) — [GIDocs link returned by the tool]
> > "…trích nguyên văn…"
>
> **Lưu ý:** … (thủ tục, thời hạn, văn bản hướng dẫn)
>
> *Thông tin tham khảo, không thay thế ý kiến luật sư.*

**English**

> **Short answer:** …
>
> **Legal basis:** Article 45, Land Law No. 31/2024/QH15 (*Luật Đất đai*; partially expired — amended by Law No. 43/2024/QH15) — [GIDocs link returned by the tool]
> > "…Vietnamese quote…" — *Unofficial translation:* "…"
>
> *Thông tin tham khảo, không thay thế ý kiến luật sư. For reference only, not a substitute for legal advice.*

## Do not / Không được

- Do not cite documents, Article numbers or dates that no tool returned.
- Do not present your own translation as official.
- Do not give a definitive answer on someone's specific dispute; explain the rules and suggest consulting a lawyer or the competent authority.
