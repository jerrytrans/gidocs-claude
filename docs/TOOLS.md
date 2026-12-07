# Công cụ GIDocs / GIDocs tools

Máy chủ / Server: `https://gidocs.app/mcp` (MCP Streamable HTTP, không cần xác thực / no authentication).
Tất cả công cụ **chỉ đọc** / All tools are **read-only** (`readOnlyHint: true`, `idempotentHint: true`).

Mọi kết quả có hai phần: `content` (văn bản cho mô hình đọc) và `structuredContent` (JSON). Nhãn hiệu lực và quan hệ luôn song ngữ, ví dụ `Còn hiệu lực (In force)`.
Every result has `content` (text for the model) and `structuredContent` (JSON). Validity and relation labels are always bilingual, e.g. `Còn hiệu lực (In force)`.

**[Tiếng Việt](#tiếng-việt) · [English](#english)**

---

## Tiếng Việt

### `tim_van_ban` — Tìm văn bản pháp luật

| Tham số | Kiểu | Bắt buộc | Ý nghĩa |
|---|---|---|---|
| `q` | chuỗi, 2–200 ký tự | có | Từ khóa hoặc số hiệu (`Luật Đất đai`, `45/2024/NĐ-CP`, `thoi han so do`) |
| `con_hieu_luc` | đúng/sai | không | Chỉ lấy văn bản còn hiệu lực |
| `so_luong` | số nguyên 1–20 | không | Số kết quả, mặc định 10 |

Trả về: tổng số kết quả và danh sách `slug`, số hiệu, tên, loại, cơ quan ban hành, ngày ban hành, ngày hiệu lực, tình trạng, tóm tắt ngắn, đường dẫn. Chỉ mục là tiếng Việt, nên dùng thuật ngữ pháp lý tiếng Việt sẽ cho kết quả tốt nhất.

### `doc_van_ban` — Đọc tổng quan văn bản

| Tham số | Kiểu | Bắt buộc | Ý nghĩa |
|---|---|---|---|
| `slug` | chuỗi | một trong hai | Mã văn bản lấy từ kết quả tìm kiếm |
| `so_hieu` | chuỗi | một trong hai | Số hiệu, ví dụ `102/2024/NĐ-CP` (gõ ND hay NĐ đều được) |
| `ngon_ngu` | `vi` \| `en` | không | `en`: kèm bản dịch tiếng Anh đã duyệt nếu có |

Trả về: thông tin văn bản, tình trạng hiệu lực, tóm tắt, danh sách Điều kèm hiệu lực từng Điều, văn bản liên quan (tối đa 60). Nếu nhiều văn bản trùng số hiệu, công cụ báo lỗi kèm danh sách `slug` để chọn, không tự đoán.

### `doc_dieu` — Đọc một Điều

| Tham số | Kiểu | Bắt buộc | Ý nghĩa |
|---|---|---|---|
| `slug` / `so_hieu` | chuỗi | một trong hai | Như trên |
| `so_dieu` | chuỗi | có | Số Điều, ví dụ `45` |
| `ngon_ngu` | `vi` \| `en` | không | Như trên |

Trả về: nguyên văn tiếng Việt của Điều (tối đa 20.000 ký tự), hiệu lực của Điều và của văn bản, đường dẫn `https://gidocs.app/van-ban/{slug}/dieu-{số}`.

### `kiem_tra_hieu_luc` — Kiểm tra hiệu lực

| Tham số | Kiểu | Bắt buộc | Ý nghĩa |
|---|---|---|---|
| `so_hieu` | mảng 1–10 chuỗi | có | Các số hiệu cần kiểm tra |

Trả về cho từng số hiệu: tình trạng, ngày ban hành, ngày hiệu lực, ngày hết hiệu lực, danh sách văn bản sửa đổi, thay thế, bãi bỏ, kèm thời điểm kiểm tra. Có thể có thêm trường `canh_bao` khi tình trạng mâu thuẫn với văn bản thay thế đã có hiệu lực.

### `van_ban_lien_quan` — Văn bản liên quan

| Tham số | Kiểu | Bắt buộc | Ý nghĩa |
|---|---|---|---|
| `slug` / `so_hieu` | chuỗi | một trong hai | Như trên |
| `loai` | mảng | không | Lọc: `can_cu`, `sua_doi`, `thay_the`, `bai_bo`, `bai_bo_mot_phan`, `huong_dan`, `hop_nhat` |
| `gom_can_cu_den` | đúng/sai | không | Lấy cả các văn bản lấy văn bản này làm căn cứ (có thể rất nhiều) |

Trả về: các nhóm quan hệ theo cả hai chiều, mỗi văn bản có số hiệu, tên, hiệu lực, đường dẫn (tối đa 150).

### Tình trạng hiệu lực

| Mã | Nhãn |
|---|---|
| `con` | Còn hiệu lực (In force) |
| `chua` | Chưa có hiệu lực (Not yet in force) |
| `mot` | Hết hiệu lực một phần (Partially expired) |
| `het` | Hết hiệu lực (Expired) |
| `ngung` | Ngưng hiệu lực (Suspended) |
| `ro` | Chưa rõ (Unknown) |

---

## English

### `tim_van_ban` — Search legal documents

| Parameter | Type | Required | Meaning |
|---|---|---|---|
| `q` | string, 2–200 chars | yes | Keywords or document number (`Luật Đất đai`, `45/2024/NĐ-CP`, `thoi han so do`) |
| `con_hieu_luc` | boolean | no | Only documents currently in force |
| `so_luong` | integer 1–20 | no | Number of results, default 10 |

Returns: the total and a list with `slug`, number, title, type, issuing body, issue date, effective date, status, short summary and link. The index is Vietnamese, so Vietnamese legal terms match best.

### `doc_van_ban` — Read document overview

| Parameter | Type | Required | Meaning |
|---|---|---|---|
| `slug` | string | one of the two | Document slug from search results |
| `so_hieu` | string | one of the two | Document number, e.g. `102/2024/NĐ-CP` (ND or NĐ both accepted) |
| `ngon_ngu` | `vi` \| `en` | no | `en`: include a reviewed English translation when one exists |

Returns: metadata, validity status, summary, list of Articles with per-Article validity, related documents (up to 60). When several documents share a number, the tool returns an error listing their slugs instead of guessing.

### `doc_dieu` — Read an Article

| Parameter | Type | Required | Meaning |
|---|---|---|---|
| `slug` / `so_hieu` | string | one of the two | As above |
| `so_dieu` | string | yes | Article number, e.g. `45` |
| `ngon_ngu` | `vi` \| `en` | no | As above |

Returns: the original Vietnamese text of the Article (up to 20,000 characters), the Article's and the document's validity, and the link `https://gidocs.app/van-ban/{slug}/dieu-{number}`.

### `kiem_tra_hieu_luc` — Check validity status

| Parameter | Type | Required | Meaning |
|---|---|---|---|
| `so_hieu` | array of 1–10 strings | yes | Document numbers to check |

Returns for each number: status, issue/effective/expiry dates and the documents that amend, replace or repeal it, plus the check time. A `canh_bao` (warning) field appears when the status conflicts with an already-effective replacing document.

### `van_ban_lien_quan` — Related documents

| Parameter | Type | Required | Meaning |
|---|---|---|---|
| `slug` / `so_hieu` | string | one of the two | As above |
| `loai` | array | no | Filter: `can_cu` (legal basis), `sua_doi` (amends), `thay_the` (replaces), `bai_bo` (repeals), `bai_bo_mot_phan` (partially repeals), `huong_dan` (implements/guides), `hop_nhat` (consolidates) |
| `gom_can_cu_den` | boolean | no | Also list documents that cite this one as their legal basis (can be many) |

Returns: relation groups in both directions; each document has number, title, validity and link (up to 150).

### Validity codes

See the table in the Vietnamese section above — labels are bilingual.

---

## Ví dụ / Example

Yêu cầu / Request:

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call",
 "params":{"name":"kiem_tra_hieu_luc","arguments":{"so_hieu":["29/2023/QH15"]}}}
```

Kết quả (rút gọn) / Result (abridged):

```text
29/2023/QH15 — Luật kinh doanh bất động sản
  Hiệu lực / Status: Hết hiệu lực một phần (Partially expired); ban hành / issued 2023-11-28; có hiệu lực / effective 2025-01-01
  https://gidocs.app/van-ban/luat-29-2023-qh15-kinh-doanh-bat-dong-san
  - Bị bãi bỏ một phần bởi (Partially repealed by): 43/2024/QH15 ...
  - Được sửa đổi, bổ sung bởi (Amended by): 47/2024/QH15 ...

Thông tin tham khảo, không thay thế ý kiến luật sư. / For reference only, not a substitute for legal advice.
```

Thử nhanh bằng dòng lệnh / Quick test from a shell:

```bash
curl -s https://gidocs.app/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```
