# Bộ kiểm tra chứng minh có thể bảo đảm điều gì? Gödel, Lean và AI

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · Tiếng Việt

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · Univ. Lille, ENSAIT, GEMTEX · IAD, Dong A University

[Mở lab tương tác](https://kimphuctran.github.io/godel-lean-ai/?lang=vi) · Mã hóa Gödel, kiểm tra trong Lean Web và mô phỏng sáu tình huống AI (EN/FR/NL/VI).

[Bản tiếng Việt (PDF)](paper/preprint-vi.pdf) · [Bản gốc tiếng Anh (PDF)](paper/preprint.pdf) · [Mã nguồn XeLaTeX](paper/) · [Mã và kết quả](reproducibility/)

Một phiếu truy cập được cấp lúc 12 giờ. Một phút sau, quyền truy cập bị thu hồi. Lúc 12 giờ 02, máy chủ vẫn chỉ thấy phiếu chưa hết hạn. Máy chủ có đủ thông tin để quyết định cho phép hay từ chối hay không?

Hãy so sánh với một máy tính đã thử một triệu chứng minh mà chưa tìm được chứng minh hợp lệ. Khi nào nó được phép kết luận rằng không có chứng minh nào? Bài viết phân biệt hai giới hạn, một do thiếu thông tin quan sát và một do khả năng tính toán. Một bổ đề ngắn chỉ ra khi nào cả hai câu trả lời đều có thể được xác nhận bằng chứng chỉ hữu hạn.

## Sáu tình huống

Giả sử sáu tình huống có cùng xác suất. Máy chủ nhận được cùng một thông tin trong hai tình huống thuộc mỗi nhóm.

| Quan sát | Hai quyết định đúng | Khi không được phép sai |
| --- | --- | --- |
| A | Cho phép, cho phép | Cho phép |
| B | Cho phép, từ chối | Hoãn |
| C | Từ chối, từ chối | Từ chối |

Nếu buộc phải trả lời, quy tắc tốt nhất đúng ở **5/6** tình huống. Nếu không được sai, máy chủ chỉ có thể quyết định ở **4/6** tình huống. Muốn xử lý cả sáu, máy chủ cần phân biệt được hai trường hợp ở nhóm B bằng thông tin còn hiệu lực khi thực thi.

## Chạy lại ví dụ

Từ thư mục gốc, dùng Python 3.8 trở lên. Lệnh đầu đối chiếu kết quả của bốn chương trình với dữ liệu đã lưu. Lệnh thứ hai kiểm tra thêm ba tệp Lean khi đã cài phiên bản ghi trong [lean-toolchain](reproducibility/lean-toolchain).

```sh
python3 -I run_checks.py
python3 -I run_checks.py --lean
```

Bắt đầu từ [modus ponens](reproducibility/LogicExample.lean), sau đó so sánh [cổng tĩnh](reproducibility/LeanExamples.lean) với [cổng có phiên bản và thời hạn](reproducibility/DynamicAccess.lean). Chứng minh dựa trên giả thiết máy chủ nhìn thấy trạng thái có thẩm quyền tại lúc thực thi. Phần bất toàn Gödel được chứng minh trong bài viết.

Kim Phuc Tran (2026). *What a Proof Checker Can Promise: Gödel, Lean, and AI*. Bản thảo công bố ngày 29 tháng 12 năm 2026.
