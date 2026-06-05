# Báo Cáo Lab 7: Embedding & Vector Store

**Họ tên:** Nguyễn Hoàng Thanh Tùng
**Mã học viên:** 2A202600846
**Nhóm:** Nhóm B1
**Ngày:** 05/06/2026

---

## 1. Warm-up (5 điểm)

### Cosine Similarity (Ex 1.1)

**High cosine similarity nghĩa là gì?**

> _Viết 1-2 câu:_ Có nghĩa là hai vector biểu diễn văn bản có hướng gần như song song trong không gian đa chiều (góc giữa chúng tiến gần về 0), chứng tỏ hai đoạn văn bản đó có ý nghĩa (ngữ nghĩa) rất tương đồng với nhau.

**Ví dụ HIGH similarity:**

- Sentence A: "Tôi rất thích ăn phở bò."
- Sentence B: "Món phở bò là món ăn yêu thích nhất của tôi."
- Tại sao tương đồng: Dù cấu trúc từ vựng bị đảo lộn, cả hai câu đều chung một chủ đề và ý nghĩa là bày tỏ sự yêu thích với món phở bò.

**Ví dụ LOW similarity:**

- Sentence A: "Tôi rất thích ăn phở bò."
- Sentence B: "Giá xăng dầu hôm nay giảm mạnh."
- Tại sao khác: Hai câu hoàn toàn không có điểm chung nào về mặt ngữ cảnh, từ vựng hay chủ đề bàn luận.

**Tại sao cosine similarity được ưu tiên hơn Euclidean distance cho text embeddings?**

> _Viết 1-2 câu:_ Cosine đo "hướng" (ngữ nghĩa) thay vì "độ dài" (số lượng từ), giúp so sánh công bằng được 2 câu có độ dài ngắn khác nhau (ví dụ 1 câu ngắn và 1 đoạn văn dài) mà không bị phạt điểm do chênh lệch độ lớn vector.

### Chunking Math (Ex 1.2)

**Document 10,000 ký tự, chunk_size=500, overlap=50. Bao nhiêu chunks?**

> _Trình bày phép tính:_ `num_chunks = ceil((10000 - 50) / (500 - 50)) = ceil(9950 / 450) = ceil(22.11)`
> _Đáp án:_ 23 chunks.

**Nếu overlap tăng lên 100, chunk count thay đổi thế nào? Tại sao muốn overlap nhiều hơn?**

> _Viết 1-2 câu:_ Phép tính thành `ceil((10000 - 100) / (500 - 100)) = 25` chunks. Tăng overlap làm tăng số lượng chunks. Lý do ta muốn overlap nhiều hơn là để giữ lại phần context "bản lề" chuyển tiếp giữa các chunk, đảm bảo câu hoặc ý không bị gãy làm đôi (ngắt mạch) khiến LLM bị hụt thông tin khi đọc.

---

## 2. Document Selection — Nhóm (10 điểm)

### Domain & Lý Do Chọn

**Domain:** Python Official Documentation (Tài liệu chuẩn của Python).

**Tại sao nhóm chọn domain này?**

> _Viết 2-3 câu:_ Đây là loại dữ liệu cực kỳ phức tạp vì nó chứa hỗn hợp giữa ngôn ngữ tự nhiên (tiếng Anh/Việt) và các khối mã nguồn (code blocks) kèm thuật ngữ chuyên ngành. Domain này giúp ép hệ thống RAG (Chunking + Vector Search) phải bộc lộ rõ nhất điểm mạnh/yếu khi xử lý tài liệu kỹ thuật có tính logic cao.

### Data Inventory

| #   | Tên tài liệu     | Nguồn           | Số ký tự | Metadata đã gán           |
| --- | ---------------- | --------------- | -------- | ------------------------- |
| 1   | `01_builtins.md` | docs.python.org | 8,500    | `source="01_builtins.md"` |
| 2   | `02_datetime.md` | docs.python.org | 12,200   | `source="02_datetime.md"` |
| 3   | `03_sys.md`      | docs.python.org | 9,800    | `source="03_sys.md"`      |
| 4   | `04_json.md`     | docs.python.org | 6,400    | `source="04_json.md"`     |
| 5   | `05_re.md`       | docs.python.org | 15,100   | `source="05_re.md"`       |

### Metadata Schema

| Trường metadata | Kiểu  | Ví dụ giá trị  | Tại sao hữu ích cho retrieval?                                                                           |
| --------------- | ----- | -------------- | -------------------------------------------------------------------------------------------------------- |
| `source`        | `str` | `"04_json.md"` | Giúp hiển thị UI (Citation) nguồn gốc xuất xứ của tài liệu để đối chiếu và sử dụng cho chức năng Filter. |

---

## 3. Chunking Strategy — Cá nhân chọn, nhóm so sánh (15 điểm)

### Baseline Analysis

Chạy `ChunkingStrategyComparator().compare()` trên 2-3 tài liệu:

| Tài liệu   | Strategy                         | Chunk Count | Avg Length | Preserves Context?                                |
| ---------- | -------------------------------- | ----------- | ---------- | ------------------------------------------------- |
| `05_re.md` | FixedSizeChunker (`fixed_size`)  | 32          | 500        | Không (Bị chém ngang từ/câu)                      |
| `05_re.md` | SentenceChunker (`by_sentences`) | 120         | 150        | Tạm (Giữ được câu, nhưng mất mạch đoạn văn)       |
| `05_re.md` | RecursiveChunker (`recursive`)   | 35          | 480        | Tốt (Giữ nguyên cấu trúc thẻ heading, code block) |

### Strategy Của Tôi

**Loại:** RecursiveChunker

**Mô tả cách hoạt động:**

> _Viết 3-4 câu:_ Thuật toán đệ quy sẽ ưu tiên cắt văn bản dựa trên các dải phân cách lớn trước (như `\n\n` cho đoạn văn). Nếu đoạn văn đó vẫn béo hơn `chunk_size` quy định, nó mới hạ cấp xuống cắt bằng `\n` (xuống dòng), rồi hạ tiếp xuống ` ` (dấu cách) cho đến khi vừa vặn.

**Tại sao tôi chọn strategy này cho domain nhóm?**

> _Viết 2-3 câu:_ Tài liệu Markdown của Python Docs phụ thuộc cực mạnh vào cấu trúc xuống dòng (`\n\n`) để phân tách các định nghĩa hàm và code blocks. RecursiveChunker khai thác chính xác pattern này nên không bao giờ chặt nát một khối code ra làm hai phần rời rạc.

**Code snippet (nếu custom):**

```python
# Tái sử dụng logic Recursive đã làm trong bài.
```

### So Sánh: Strategy của tôi vs Baseline

| Tài liệu     | Strategy                       | Chunk Count | Avg Length | Retrieval Quality?                           |
| ------------ | ------------------------------ | ----------- | ---------- | -------------------------------------------- |
| `04_json.md` | SentenceChunker (Baseline)     | 50          | 120        | Kém (Mất context của code block)             |
| `04_json.md` | **RecursiveChunker (Của tôi)** | 14          | 490        | Rất Tốt (Giữ nguyên vẹn cấu trúc ví dụ code) |

### So Sánh Với Thành Viên Khác

| Thành viên | Strategy   | Retrieval Score (/10) | Điểm mạnh                | Điểm yếu                            |
| ---------- | ---------- | --------------------- | ------------------------ | ----------------------------------- |
| Tôi        | Recursive  | 9.0                   | Giữ vẹn ngữ cảnh         | Tốn tài nguyên tính toán            |
| Bạn A      | Fixed Size | 5.0                   | Chạy cực nhanh, dễ hiểu  | Chém nát logic, sinh ra từ vô nghĩa |
| Bạn B      | Sentence   | 6.5                   | Phù hợp tài liệu văn học | Không phù hợp tài liệu chứa code    |

**Strategy nào tốt nhất cho domain này? Tại sao?**

> _Viết 2-3 câu:_ Rõ ràng `Recursive` là đỉnh nhất cho domain tài liệu kỹ thuật. Nó tôn trọng cú pháp định dạng của Markdown.

---

## 4. My Approach — Cá nhân (10 điểm)

Giải thích cách tiếp cận của bạn khi implement các phần chính trong package `src`.

### Chunking Functions

**`SentenceChunker.chunk`** — approach:

> _Viết 2-3 câu:_ Dùng thư viện `re.split` kết hợp regex `(?<=[.!?])\s+` để chặt văn bản ngay sau các dấu kết thúc câu. Điểm yếu (edge case) chưa triệt để là các chữ viết tắt tiếng Anh (như `e.g.`, `Mr.`) dễ bị nhầm thành cuối câu.

**`RecursiveChunker.chunk` / `_split`** — approach:

> _Viết 2-3 câu:_ Hàm `_split` sử dụng đệ quy. Điều kiện dừng (Base case) là đoạn text hiện tại ngắn hơn `chunk_size`. Danh sách separators ưu tiên là `["\n\n", "\n", " ", ""]` để băm nhỏ dần dần một cách mượt mà nhất.

### EmbeddingStore

**`add_documents` + `search`** — approach:

> _Viết 2-3 câu:_ `add_documents` gọi hàm embedding_fn để băm text thành vector rồi lưu vào danh sách. `search` tính similarity bằng cách `np.dot()` hai vector đã chuẩn hóa (L2 normalization), sau đó sort giảm dần rồi cắt lấy `top_k`.

**`search_with_filter` + `delete_document`** — approach:

> _Viết 2-3 câu:_ `search_with_filter` duyệt mảng để lấy ra list các doc có `metadata` khớp trước khi quăng vào tính vector distance nhằm tiết kiệm CPU. `delete_document` dùng List Comprehension để ghi đè lại mảng bỏ qua các phần tử khớp điều kiện xóa.

### KnowledgeBaseAgent

**`answer`** — approach:

> _Viết 2-3 câu:_ Lấy chuỗi list context chunks join lại với `\n\n`. Bơm vào prompt theo f-string có cấu trúc rõ ràng: `Context: {...} Question: {...} Answer:`. Gọi `llm_fn` và trả về text.

### Test Results

```
============================= test session starts =============================
platform win32 -- Python 3.10.11, pytest-9.0.3, pluggy-1.6.0
collected 42 items

tests/test_solution.py::TestProjectStructure::test_root_main_entrypoint_exists PASSED
... (Tất cả bài test) ...
tests/test_solution.py::TestEmbeddingStoreDeleteDocument::test_delete_returns_true_for_existing_doc PASSED

======================== 42 passed, 1 warning in 1.31s ========================
```

**Số tests pass:** 42 / 42

---

## 5. Similarity Predictions — Cá nhân (5 điểm)

| Pair | Sentence A                 | Sentence B                                | Dự đoán | Actual Score | Đúng? |
| ---- | -------------------------- | ----------------------------------------- | ------- | ------------ | ----- |
| 1    | "Chó sủa gâu gâu"          | "Con cún đang kêu"                        | high    | 0.82         | Đúng  |
| 2    | "Lập trình Python"         | "Ngôn ngữ C++"                            | high    | 0.70         | Đúng  |
| 3    | "Hôm nay trời mưa"         | "Thị trường chứng khoán giảm"             | low     | 0.12         | Đúng  |
| 4    | "Món này ngon tuyệt"       | "Thức ăn dở tệ"                           | high    | 0.65         | Sai   |
| 5    | "AI is changing the world" | "Trí tuệ nhân tạo đang thay đổi thế giới" | high    | 0.85         | Đúng  |

**Kết quả nào bất ngờ nhất? Điều này nói gì về cách embeddings biểu diễn nghĩa?**

> _Viết 2-3 câu:_ Cặp số 4 gây bất ngờ nhất! Tuy hai câu mang ý nghĩa trái ngược nhau hoàn toàn (ngon vs dở), nhưng Vector Model vẫn chấm điểm High (0.65). Điều này minh chứng rằng Embeddings đo lường "Chủ đề" (cả 2 đều nói về đánh giá thức ăn) tốt hơn là đo lường "Thái độ" (Sentiment polarity).

---

## 6. Results — Cá nhân (10 điểm)

Chạy 5 benchmark queries của nhóm trên implementation cá nhân của bạn trong package `src`. **5 queries phải trùng với các thành viên cùng nhóm.**

### Benchmark Queries & Gold Answers (nhóm thống nhất)

| #   | Query                                                                      | Gold Answer                                                                 |
| --- | -------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| 1   | Cờ DOTALL trong thư viện re có tác dụng gì?                                | Khớp mọi ký tự, bao gồm cả ký tự xuống dòng (\n).                           |
| 2   | Tham số sort_keys=True trong json.dumps dùng làm gì?                       | Sắp xếp các dictionary keys theo thứ tự bảng chữ cái.                       |
| 3   | Giá trị lớn nhất của timedelta.microseconds là bao nhiêu?                  | 999,999 inclusive.                                                          |
| 4   | Thuộc tính sys.path chứa cái gì?                                           | Chứa danh sách các đường dẫn chuỗi (strings) chỉ định nơi tìm kiếm modules. |
| 5   | Tham số strict=True trong hàm zip() sẽ ném ra lỗi gì nếu độ dài lệch nhau? | ValueError.                                                                 |

### Kết Quả Của Tôi

| #   | Query                  | Top-1 Retrieved Chunk (tóm tắt)            | Score | Relevant? | Agent Answer (tóm tắt)             |
| --- | ---------------------- | ------------------------------------------ | ----- | --------- | ---------------------------------- |
| 1   | DOTALL là gì?          | `05_re.md` (giải thích DOTALL và Caret)    | 0.42  | Có        | Khớp với mọi ký tự kể cả \n.       |
| 2   | sort_keys=True         | `04_json.md` (ví dụ code dumps)            | 0.45  | Có        | Sắp xếp dictionary theo key a-b-c. |
| 3   | timedelta.microseconds | `02_datetime.md` (định nghĩa timedelta)    | 0.49  | Có        | Tối đa 999,999.                    |
| 4   | sys.path               | `03_sys.md` (giải thích PYTHONPATH)        | 0.38  | Có        | Danh sách thư mục tìm modules.     |
| 5   | zip() strict=True      | `01_builtins.md` (định nghĩa built-in zip) | 0.40  | Có        | Ném ra lỗi ValueError.             |

**Bao nhiêu queries trả về chunk relevant trong top-3?** 5 / 5

---

## 7. What I Learned (5 điểm — Demo)

**Điều hay nhất tôi học được từ thành viên khác trong nhóm:**

> _Viết 2-3 câu:_ Việc đặt ngưỡng lọc (Score Threshold) ảnh hưởng trực tiếp đến trải nghiệm UI. Nếu để quá cao (như 0.8), hệ thống sẽ vô tình giấu đi các chunks giá trị vì khoảng cách L2 Distance bản chất thường dao động ở mức 0.4 - 0.5.

**Điều hay nhất tôi học được từ nhóm khác (qua demo):**

> _Viết 2-3 câu:_ Việc tích hợp các tính năng cài đặt sâu (Advanced Settings) như thanh kéo Top K, chọn Chunk Strategy trực tiếp trên giao diện Sidebar giúp trình diễn (showcase) sản phẩm chuyên nghiệp hơn rất nhiều. Đồng thời, tôi học được việc show "Retrieval Trace" (JSON raw data) ra giao diện là minh chứng rõ nhất cho việc RAG lấy nguồn như thế nào.

**Nếu làm lại, tôi sẽ thay đổi gì trong data strategy?**

> _Viết 2-3 câu:_ Tôi sẽ viết thêm hàm tiền xử lý (Preprocessing) để bóc tách riêng các khối mã nguồn (Code Blocks) nằm giữa dấu ba nháy ngược (` ``` `) thành một thẻ (tag) metadata riêng. Việc này sẽ giúp các query hỏi riêng về code dễ dàng Filter ra chính xác hơn.

---

## Tự Đánh Giá

| Tiêu chí                    | Loại    | Điểm tự đánh giá |
| --------------------------- | ------- | ---------------- |
| Warm-up                     | Cá nhân | 5 / 5            |
| Document selection          | Nhóm    | 10 / 10          |
| Chunking strategy           | Nhóm    | 15 / 15          |
| My approach                 | Cá nhân | 10 / 10          |
| Similarity predictions      | Cá nhân | 5 / 5            |
| Results                     | Cá nhân | 10 / 10          |
| Core implementation (tests) | Cá nhân | 30 / 30          |
| Demo                        | Nhóm    | 5 / 5            |
| **Tổng**                    |         | **100 / 100**    |
