# Kế hoạch công việc còn lại theo từng thành viên (08/12 – 23/12/2026)

- **Cập nhật điều phối: 15/12/2026.** Dùng phần này làm kế hoạch hiện hành; các mốc 08–15/12 và trạng thái “đang chờ” trong phần lịch sử bên dưới không còn là đầu việc tương lai. Tình trạng kỹ thuật mới nhất có bằng chứng trong hồ sơ là đến 13/12; không tự xem các việc sau ngày đó là đã hoàn thành nếu chưa có log/artefact cập nhật.
- **Mục tiêu chung:** chốt hồ sơ và cấu hình demo trước tối 22/12; bảo vệ ngày 23/12. Phạm vi demo giữ ở phân loại ROI trên bàn test. Không mở rộng sang tự định vị hay thay mô hình sát ngày bảo vệ nếu chưa đủ thời gian kiểm thử hồi quy.

## Việc còn lại theo thành viên — cập nhật 15/12

| Thành viên | Việc ưu tiên và bàn giao | Hạn |
| :--- | :--- | :--- |
| **Trần Hoàng Hôn** | Điều phối xác nhận trạng thái từng bàn giao; đồng bộ Word/PDF, 15 slide, speaker notes và bảng truy vết theo đúng log cuối; rà placeholder, nguồn số liệu, lịch bảo vệ và phạm vi; xin review chéo; sao lưu bộ phát hành; điều hành diễn tập và chốt bản cuối. | Kiểm kê 16/12; review/ứng viên 19–20/12; đóng băng 22/12 |
| **Nguyễn Duy Khang** | Rà bảng phân bố và cách trình bày dữ liệu/giới hạn: 10 lớp, nền, P.104/P.111, R.301a/W.209, rò rỉ cảnh và tập sạch thiếu lớp; xác nhận ảnh/mẫu demo có nguồn và thống nhất với báo cáo; chuẩn bị Q&A, không bổ sung dữ liệu vào split đã khóa. | Rà nội dung 17–19/12; diễn tập 21–22/12 |
| **Phạm Thành Trung** | Đối chiếu metric ROI FP32/INT8, YOLO và weather với đúng split, cỡ mẫu, ngưỡng và nguồn; kiểm tra kết luận không đánh đồng crop với detector/toàn pipeline hay kết quả host với kết quả trên bo; chạy test mô hình liên quan nếu có thay đổi; chuẩn bị Q&A. Không train/tune lại chỉ để cải thiện con số. | Bảng số liệu 18–19/12; diễn tập 21–22/12 |
| **Hoàng Cao Sơn** | Đối chiếu metadata/checksum/kích thước/toán tử của model INT8 với artefact phát hành; rà bảng TinyML/Pareto theo log thật. Chỉ cập nhật xác minh thiết bị khi có log sau PR #32; thiếu số đo thì ghi rõ N/A/chưa đo, không ước lượng. Chạy test TinyML liên quan nếu có thay đổi và chuẩn bị Q&A. | Bàn giao trạng thái 18–19/12; diễn tập 21–22/12 |
| **Vũ Văn Duy** | Nếu phần cứng sẵn sàng, build/nạp firmware sau PR #32, chạy smoke test và ghi log gắn với phiên bản model/firmware; kiểm tra pipeline/cảnh báo/ngoại vi và đo thông số có dụng cụ. Nếu không xác minh được, bàn giao rõ trạng thái chưa xác minh và giữ cấu hình đã có bằng chứng. Khóa demo bàn, video/log dự phòng, nguồn/cáp dự phòng; diễn tập hai lượt. | Log hoặc xác nhận chưa xác minh 18/12; khóa demo 20/12; diễn tập 21–22/12 |

### Các mốc và phụ thuộc chung

1. **16/12:** Hôn mở kiểm kê chung; mỗi người xác nhận phiên bản artefact và việc nào còn mở.
2. **18/12:** Duy gửi log sau PR #32 hoặc xác nhận không có phép đo mới. Sơn chỉ cập nhật trạng thái TinyML từ minh chứng này; Hôn quyết định có cập nhật số liệu vào hồ sơ hay giữ số đã xác minh trước đó.
3. **19/12:** Khang, Trung, Sơn bàn giao phần dữ liệu, metric và TinyML đã rà; Hôn ghép ứng viên báo cáo/slide để review chéo.
4. **20/12:** Khóa ứng viên phát hành và sao lưu; mục chưa đo/chưa xác minh phải được ghi rõ trong báo cáo, slide và lời trình bày.
5. **21–22/12:** Diễn tập ít nhất hai lượt, gồm demo trực tiếp và chuyển sang fallback; sau 22/12 chỉ sửa lỗi có ảnh hưởng đến tính đúng đắn hoặc khả năng trình bày.
6. **23/12:** Bảo vệ theo lịch đã đăng ký; demo trên bàn/giá đỡ cố định, không thử nghiệm trên đường công cộng.

- **Cổng fallback:** Nếu đến 18/12 chưa có log bo sau PR #32, không chờ phép đo để hoàn thành hồ sơ: giữ số đo bo đã xác minh ngày 12/12 với chú thích đó là kết quả trước PR #32; ghi rõ mA và trạng thái sau PR #32 chưa đo/chưa xác minh; dùng demo ROI có kiểm soát và video/log đã kiểm chứng.

- **Đề tài:** Hệ thống nhận diện biển báo giao thông đường bộ Việt Nam cho xe máy trong điều kiện thời tiết phức tạp dựa trên Edge AI & TinyML (`CE340.G12.LT.TTNT` — Nhóm 007)
- **Mốc lập kế hoạch:** Chiều `08/12/2026` (cuối Tuần 7, sau PR #15–#18); **cập nhật tiến độ ngày `11/12/2026`** (sau khi merge PR #20–#24, #27, **PR #29**, **PR #30** & đẩy commit `1817477`):
  - **Đã xong (`09–11/12`):** `[T9]-1` ROI Classifier 11 lớp FP32 + `YOLOv8n VR-TSD 640` (**PR #21**), `[S5]` `tflm_device_verified=true` (**PR #20**), `[S6]` Pruning/Pareto SSD (**PR #22**), `[S8]` Full INT8 ROI 11 lớp (**PR #23**), `[K5]-1` rà nhãn lớp 4 & đóng Issue #19 (**PR #24**), **Issue #25 bước B phần dữ liệu** (`clean_val.csv`/`clean_test.csv`, **PR #29**), xuất đủ 4 tệp CSV dự đoán từng crop FP32 & INT8 (commit `1817477` — gỡ chặn **PR #26**), **Issue #25 bước B phần chấm mô hình + 4 kịch bản thời tiết YOLO** (**PR #30**, đã review & khớp `0,00 pp` với đối chiếu ROI `[H11]`), đồng bộ truy vết / Báo cáo Word / Slide / kịch bản demo (`[H11]`).
  - **Đường găng tiếp theo (`11–15/12`):** (1) **Duy** nạp đo bo thật ROI 11 lớp INT8 + `mA` + soak 30 phút (`[D8]-2`); (2) **Khang** hoàn thiện & bỏ Draft **PR #26** (`[K5]-3`, đã có 4 CSV dự đoán); (3) **Sơn** phối hợp Duy hoàn thiện Pareto cuối sau `[D8]-2`; (4) **Hôn** cập nhật số đo bo thật `[D8]-2`, điền ghi chú buổi `09/12` + lịch bảo vệ, ghép ảnh/video demo và đóng băng hồ sơ `[H12]`.
- **Các mốc cứng toàn nhóm:**
  - **23h59 ngày 08/12/2026:** Nộp `Báo cáo Tuần 7 CE340.pdf` và **tự chốt phạm vi nội bộ ngay** (không chờ hỏi thầy: thực tế chạy **10 lớp**, nhánh demo chính **ROI Classifier 11 lớp INT8**, lấy log bo + `CSV,alert` làm bằng chứng; báo/cập nhật lại Đề cương nếu cần)
  - **09/12/2026:** Tham dự buổi học về **cách trình bày báo cáo & slide** cùng ThS. Phan Đình Duy; đã đăng ký bảo vệ ngày `23/12/2026`
  - **10/12/2026:** Khóa model ROI Classifier 11 lớp FP32 (`[T9]-1`) và đóng Issue #19 (`[K5]-1`)
  - **12/12/2026 (Cổng kỹ thuật):** Giao ROI Classifier 11 lớp INT8 (`[S8]`) + tự chốt khóa demo trên bàn test hay bật tự định vị nếu đạt trên bo
  - **13–14/12/2026:** Đo xong bo thật (`FPS`, `latency`, `Arena`, `RAM`, `mA`, soak 30 phút), quay video demo 1–2 phút và chốt toàn bộ bảng số liệu
  - **15/12/2026:** Đóng băng Báo cáo đồ án (Word/PDF), 15 Slide, mã nguồn sạch và bản backup ngoài Git
  - **23/12/2026:** Bảo vệ & demo trực tiếp theo lịch đã đăng ký (Tuần 9)

## Ai có thể làm NGAY từ 11/12 mà KHÔNG cần chờ ai?

| Thành viên | Việc làm ngay (11/12, không cần chờ) | Việc PHẢI CHỜ người khác (chặn đường găng) |
| :--- | :--- | :--- |
| **Vũ Văn Duy** (`26410031`) *(Đường găng số 1)* | **Đã gỡ chặn từ `[S8]` (PR #23):** nạp ngay `traffic_sign_model_int8.h` của **ROI Classifier 11 lớp INT8** (`0,99 MB`) lên ESP32-S3-CAM để đo `[D8]-2` (`Arena`, `Invoke`, `FPS`, `RAM/PSRAM`, `mA` qua USB tester, soak 30 phút), đo bù `mA` cho `SSD INT8` (`[D6]`), hiệu chỉnh `traffic_sign_alert` và làm giá đỡ/hộp demo. | Chờ **Khang** (`[K5]-3`, PR #26) chốt bộ mẫu đại diện (ca dễ + ca khó) để quay video demo 1–2 phút và xuất `CSV,alert` cuối (`13–14/12`). |
| **Nguyễn Duy Khang** (`26410055`) | **Đã gỡ chặn PR #26 từ commit `1817477` (`11/12`):** dùng 4 file `roi_classifier*_predictions_{val,test}.csv` đã có trên `main` để kiểm chứng `H1–H5`, chốt bộ mẫu test bàn cho Duy và bỏ Draft **PR #26** (`[K5]-3`) trước `13/12`. *(PR #29 bước B Issue #25 đã xong và merge!)* | Rà khớp bản ghép Báo cáo/Slide cuối cùng cùng **Hôn** (`14–15/12`). |
| **Phạm Thành Trung** (`26410141`) | **Đã xong PR #30 (`11/12`, bước B Issue #25 + 4 weather YOLO)!** Phối hợp **Duy** chốt cổng kỹ thuật `12/12` (`[T9]-3`); đã chạy lại kịch bản `rain` sau bản vá RGB ngày 17/12 (full 47,28%, clean 67,03%); rà cuối số liệu/slide (`[T9]-4`). | Không còn bị chặn đầu vào; chỉ hỗ trợ nếu đo bo `[D8]-2` cần bản nhẹ hơn (`α=0,35` / `96×96`). |
| **Hoàng Cao Sơn** (`25730061`) | Ghi nhận đối chiếu tập sạch ROI INT8 (đã khớp `0,00 pp` giữa PR #30 và `[H11]`, chênh lệch nhẹ CSV `1817477` vs PR #23 đã làm rõ ở PR #26); đồng hành cùng **Duy** khi nạp đo bo thật `[D8]-2`. | **Chờ Duy** giao log bo thật ROI INT8 & dòng `mA` (`[D8]-2`) để cập nhật `tflm_device_verified: true`, bảng Pareto & `pareto_tradeoff.png` cuối. |
| **Trần Hoàng Hôn** (`26410046`) | Điền ghi chú buổi hướng dẫn `09/12` & xác nhận ngày bảo vệ đã đăng ký; đôn đốc `[D8]-2` & PR #26; chủ trì chốt Cổng kỹ thuật `12/12` (đã soạn sẵn dự thảo checklist). *(Đã xong review/vá PR #30, sinh & chèn `Hình 4.3`–`4.4` Tuần 8 vào Word kèm tự cập nhật Mục lục/Danh mục hình-bảng, nhúng đủ Speaker Notes `15/15` Slide và đồng bộ toàn bộ kế hoạch cá nhân.)* | Chờ **Duy** (`[D8]-2` log bo/mA/ảnh/video), **Khang** (merge PR #26) và **Sơn** (Pareto cuối) để xóa 2 mục `[CẬP NHẬT]` cuối cùng và đóng băng hồ sơ `[H12]` (`15/12`). |

## Danh sách kế hoạch cá nhân

| STT | Thành viên | MSSV | Vai trò | Kế hoạch chi tiết |
| :-: | :--- | :---: | :--- | :--- |
| 1 | Trần Hoàng Hôn | `26410046` | Trưởng nhóm, ngoại vi, tích hợp & báo cáo | [01_plan_tran_hoang_hon.md](./01_plan_tran_hoang_hon.md) |
| 2 | Nguyễn Duy Khang | `26410055` | Dữ liệu và tăng cường ảnh | [02_plan_nguyen_duy_khang.md](./02_plan_nguyen_duy_khang.md) |
| 3 | Phạm Thành Trung | `26410141` | Huấn luyện và đánh giá mô hình | [03_plan_pham_thanh_trung.md](./03_plan_pham_thanh_trung.md) |
| 4 | Hoàng Cao Sơn | `25730061` | Tối ưu hóa TinyML (INT8, Pruning, Pareto) | [04_plan_hoang_cao_son.md](./04_plan_hoang_cao_son.md) |
| 5 | Vũ Văn Duy | `26410031` | Phần cứng, firmware ESP32-S3 & demo | [05_plan_vu_van_duy.md](./05_plan_vu_van_duy.md) |

## Đường găng phụ thuộc (Critical Path — cập nhật 11/12)

```mermaid
flowchart LR
    T9["✅ Trung [T9]-1<br/>ROI 11 lớp FP32 + YOLO 640<br/>(PR #21 đã merge)"] --> S8["✅ Sơn [S8]<br/>Full INT8 ROI 11 lớp 0,99 MB<br/>(PR #23 đã merge)"]
    S56["✅ Sơn [S5][S6]<br/>SSD verified + Pruning/Pareto<br/>(PR #20/#22 đã merge)"] --> H11["✅ Hôn [H11]<br/>Truy vết + Báo cáo/Slide đợt 2<br/>(đồng bộ 11/12)"]
    K51["✅ Khang [K5]-1<br/>Đóng Issue #19<br/>(PR #24 đã merge)"] --> I25B["✅ Khang [Issue #25 B]<br/>clean_val / clean_test<br/>(PR #29 đã merge 11/12)"]
    I25B --> EVALB["✅ Trung [Issue #25 B + Weather]<br/>ROI sạch + YOLO sạch + 4 weather<br/>(PR #30 đã merge 11/12)"]
    T9 --> PRED["✅ Hôn (1817477)<br/>Xuất 4 CSV dự đoán FP32/INT8<br/>(đã lên main 11/12)"]
    S8 --> PRED
    PRED --> K53["Khang [K5]-3 (PR #26)<br/>Kiểm chứng H1-H5 & bộ mẫu bàn<br/>(11-13/12)"]
    S8 --> D8["🔥 Duy [D8]-2 (Đường găng #1)<br/>Nạp bo đo FPS/Arena/mA/Soak<br/>(11-13/12)"]
    D8 --> D8V["Duy & Nhóm [D8]-3<br/>Hộp/giá đỡ + CSV,alert + Video 1-2p<br/>(13-14/12)"]
    K53 --> D8V
    D8 --> S8F["Sơn [S8]<br/>Chốt Pareto & Bảng 4.2 cuối<br/>(13-14/12)"]
    D8V --> H12["Hôn & Nhóm [H12]<br/>Báo cáo + Slide + Đóng băng repo<br/>(14-15/12)"]
    S8F --> H12
    EVALB --> H12
    H11 --> H12
```

## Tài liệu gốc đối chiếu

- [Kế hoạch thực hiện Tuần 8.md](../K%E1%BA%BF%20ho%E1%BA%A1ch%20th%E1%BB%B1c%20hi%E1%BB%87n%20Tu%E1%BA%A7n%208.md)
- [bang_truy_vet_so_lieu.md](../06_reports_slides/bang_truy_vet_so_lieu.md)
