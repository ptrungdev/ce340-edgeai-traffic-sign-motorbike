# Phần mô hình — Phạm Thành Trung, chuẩn bị bảo vệ 23/12/2026

Đã đối chiếu số liệu ngày **17/12**; đây là ghi chú để trình bày và gửi trưởng nhóm, không phải xác nhận đã diễn tập trực tiếp.

## Lời trình bày slide 10, khoảng 65 giây

Em phụ trách huấn luyện, đánh giá và bàn giao mô hình. Nhóm có hai nhánh: YOLO tìm vị trí và phân loại biển trên toàn ảnh, còn MobileNetV2 ROI phân loại vùng ảnh đã cắt để chạy trên ESP32-S3.

YOLOv8n VR-TSD fine-tune trên Dataset v3 đạt test mAP50 73,69% trên đủ 10 loại biển. Sau kiểm tra rò rỉ cảnh, test sạch đạt 83,07% nhưng chỉ còn sáu lớp có mẫu; trên cùng sáu lớp đó, tập đầy đủ đạt 90,13%. Vì vậy chưa thể kết luận đã đạt mục tiêu đủ 10 lớp.

ROI FP32 đạt Top-1 81,89% trên test crop đầy đủ, còn test sạch là 71,06%; INT8 sạch đạt 68,09%. Chúng em giữ checkpoint và ngưỡng, không điều chỉnh theo test. Benchmark mưa đã sửa đúng thứ tự màu đạt mAP50 47,28%; mờ chuyển động là kịch bản khó nhất trong bốn phép thử.

Nhóm giữ ROI S8 cho demo vì S9 chưa cải thiện rõ trên bo. Điểm crop, mAP detector và kết quả cảnh báo trên camera là ba phép đo khác nhau.

## Bảng nhớ số liệu

| Phép đo | Kết quả cần nhớ | Phạm vi |
|---|---|---|
| YOLOv8n VR-TSD test đầy đủ | mAP50 73,69%, macro P 85,23%, R 59,60% | 327 ảnh, 10 lớp; có rò rỉ cảnh |
| YOLO test sạch | mAP50 83,07% | 149 ảnh, 152 bbox; chỉ 6 lớp |
| YOLO full cùng 6 lớp sạch | mAP50 90,13% | Mốc so công bằng về danh sách lớp; phân bố cảnh vẫn khác |
| ROI FP32 test đầy đủ | Top-1 81,89%, F1 77,37% | 602 crop, 11 lớp gồm nền |
| ROI FP32 test sạch | Top-1 71,06%, F1 70,55% | 235 crop, 7 lớp có mẫu |
| ROI INT8 test sạch | Top-1 68,09%, F1 66,32% | Cùng 235 crop; CSV làm tròn khớp firmware |
| YOLO thời tiết full v3 | Mưa 47,28%; mờ 36,54%; che 43,54%; đêm 57,13% | 327 ảnh tổng hợp/kịch bản; rain chạy lại 17/12 |
| ROI trên bo S8, benchmark B 12/12 | 301,7 ms, 3,3 FPS; arena pipeline 396,6 KB PSRAM | Không tự suy ra tốc độ sau PR #32 nếu chưa có log đo mới |
| Kiểm tra ngoài jbfbz | Đúng 93/113 crop biển = 82,3%; nền báo nhầm 25/239 = 10,5% | Chỉ 3 lớp biển + nền, có auto-contrast; không phải accuracy đủ 10 lớp |

## Câu hỏi thường gặp

**Em làm gì?** Chuẩn bị pipeline train/benchmark, thử SSD/YOLO/ROI/ESPDet, fine-tune YOLO VR-TSD, train ROI 11 lớp, đóng gói batch=1 và calibration cho Sơn; kiểm tra tập sạch/thời tiết và rà số liệu.

**Tại sao hai model?** Đó là hai nhánh thử nghiệm. YOLO làm detector đối chứng trên máy; ROI S8 là model đang dùng trên bo. Demo hiện không chạy YOLO rồi ROI cùng lúc.

**ROI tự tìm biển không?** Không. Firmware demo dùng vùng cắt có kiểm soát; viewer hiển thị camera và ô ROI. Chưa chứng minh tự định vị đáng tin cậy ngoài đường.

**Top-1, Macro-F1, mAP là gì?** Top-1 là tỷ lệ crop chọn đúng lớp. Macro-F1 lấy trung bình F1 từng lớp để lớp đông không lấn lớp ít. mAP detector tính cả đúng loại và mức khớp bbox ở các ngưỡng confidence; 73,69% mAP không có nghĩa đúng 73,69% mọi lần camera nhìn thấy biển.

**Tại sao clean YOLO cao hơn full?** Clean thiếu bốn lớp và giữ nhiều cảnh dễ hơn. Chỉ so cùng danh sách lớp: full 6 lớp 90,13%, clean 83,07%; vẫn phải nêu số nhóm cảnh ít và phân bố khác, không quy toàn bộ chênh lệch cho rò rỉ.

**Rò rỉ xảy ra dù đã chia theo nhóm?** Nhóm video ban đầu có thể đứt ở khúc rẽ hoặc ảnh bị che, cùng vị trí đường lại nằm trong nhóm khác; 0 ảnh trùng pixel không bảo đảm khác biển vật lý. Khang rà lại bằng SIFT/FLANN và mắt, loại cả nhóm leak/unsure.

**Chọn checkpoint/ngưỡng thế nào?** ROI theo Macro-F1 validation; YOLO chạy 20 epoch, lấy epoch 17 có validation mAP50 cao nhất. Ngưỡng vận hành YOLO 0,531 chọn từ val cũ rồi giữ nguyên cho test đầy đủ, test sạch và thời tiết. Không lấy điểm test để chọn lại model.

**Vì sao điểm INT8 báo cáo cũ và CSV khác?** Báo cáo S8 dùng pipeline PIL/TF; CSV dùng lượng tử hóa làm tròn lroundf khớp firmware, lệch vài mẫu biên. S8 test 77,57% / F1 71,89%; CSV test 77,74% / F1 72,56%. Dùng cùng CSV để so full/clean và ghi rõ preprocessing, không trộn hai nguồn.

**Vì sao giữ S8 khi S9 offline tốt hơn?** A/B trên bo ngày 13/12 cho chênh lệch trong mức biến động, S9b làm sai một lớp trong playlist demo. Nhóm ưu tiên bản đã đo ổn định, không thay model chỉ vì điểm offline tăng.

**Tại sao chưa đạt 5 FPS?** Log S8 12/12 cho arena phải nằm trên PSRAM vì khối SRAM liên tiếp không đủ; benchmark B đạt 3,3 FPS. Model nhỏ hơn α=0,35/96 chỉ mới có phép sweep tốc độ với trọng số ngẫu nhiên; không được lấy tốc độ đó làm bằng chứng model chính xác/chạy demo đạt chuẩn.

**Có thể cải thiện tiếp không?** Hướng phát triển là ảnh camera thật, đa dạng cảnh độc lập, gom nhóm toàn cục trước split, nền khó (như P.124b) và chữ số tốc độ. QAT/model nhẹ phải đánh giá lại chất lượng và bo; chưa tuyên bố bảo đảm đạt độ trễ mục tiêu.

**Test ngoài đã độc lập hoàn toàn chưa?** Không khẳng định. jbfbz chỉ phủ ba lớp biển, nhiều ảnh cùng cảnh và đã auto-contrast. Đó là phép kiểm tra bổ sung có giới hạn, không thay test 10 lớp hoặc đánh giá ngoài đường.

## Tin nhắn ngắn gửi Hôn sau khi PR được review

Em đã rà số liệu AI với artefact nguồn và chạy lại benchmark mưa sau sửa BGR/RGB: full mAP50 47,28%, clean 67,03%, giữ epoch 17/conf 0,531. Số ROI/YOLO sạch khớp nguồn; chênh INT8 S8/CSV là khác preprocessing đã có giải thích. Em cập nhật báo cáo/slide/bản nộp và ghi chú vấn đáp; vẫn giữ S8 cho demo. Phần còn chờ là minh chứng đo bo mới, mA và video do nhóm phần cứng cung cấp.

## Việc thực hiện trực tiếp 21–22/12

- Tập nói slide 10 trong khoảng 65 giây, tránh đọc cả bảng số liệu.
- Mở đúng bản nộp cập nhật 17/12; chỉ mở slide 16 khi được hỏi về tập kiểm tra ngoài.
- Diễn tập cùng Duy để phân biệt camera viewer, vùng ROI, nhãn model và cảnh báo sau chính sách 3 khung/cooldown.
- Nếu có log sau PR #32, kiểm tra commit/model/cấu hình trước khi đổi số FPS trên slide. Không lấy số 12/12 làm phép đo firmware mới.
