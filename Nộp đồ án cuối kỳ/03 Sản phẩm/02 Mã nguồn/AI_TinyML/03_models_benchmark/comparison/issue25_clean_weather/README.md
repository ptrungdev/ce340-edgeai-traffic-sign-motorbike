# T9 — chấm lại tập sạch Issue #25 B và benchmark thời tiết YOLO

Không train lại. Giữ ROI FP32/INT8 và YOLO epoch 17; ngưỡng YOLO **0,531** từ validation cũ, ROI argmax giữ nguyên. Không chọn lại checkpoint/ngưỡng trên tập sạch.

## ROI 11 lớp: ảnh crop

| Split | Model | Full Top-1 | Clean Top-1 | Full F1, cùng lớp sạch | Clean F1 | Δ F1 (pp) |
|---|---|---:|---:|---:|---:|---:|
| val | FP32 | 88.04% | 80.72% | 89.59% | 75.55% | -14.04 |
| val | INT8 | 86.08% | 80.12% | 87.71% | 74.48% | -13.23 |
| test | FP32 | 81.89% | 71.06% | 78.03% | 70.55% | -7.48 |
| test | INT8 | 77.74% | 68.09% | 73.51% | 66.32% | -7.19 |

Full có 1.221/602 crop val/test, clean còn **332/235 crop**. Macro-F1 sạch chỉ tính lớp có mẫu: val IDs **0,2,4,5,6,7,8,9,10**; test IDs **0,2,3,4,7,8,10**. Cột Full F1 dùng cùng danh sách lớp để đối chiếu; khi tính precision, dự đoán từ lớp khác vào lớp được chấm vẫn là false positive.

Số liệu tính trực tiếp từ CSV dự đoán đã merge tại `1817477`, join chính xác `file` với clean lists (đã đối chiếu độc lập khớp tuyệt đối `0,00 pp` với `sklearn.metrics`). **Ghi chú chênh lệch nhẹ với báo cáo INT8 PR #23:** CSV test cho Top-1 **77,74%** / Macro-F1 **72,56%**, còn báo cáo PR #23 ghi **77,57% / 71,89%**. Nguyên nhân đã được làm rõ ở commit `1817477` / comment PR #26: CSV xuất bằng `quantize_tensor` (`lroundf`, khớp `build_lut()` của firmware ESP32-S3, chạy trên TF 2.10), khác bộ giải mã `PIL.Image` / TF 2.22 ở PR #23 đúng `4` mẫu biên val và `1` mẫu biên test. Không tự sửa dự đoán để ép khớp; mọi phép tính tập sạch đều dùng cùng một bộ CSV để nhất quán. FP32 CSV khớp báo cáo train 81,89% / 77,37%.

## YOLOv8n VR-TSD: toàn ảnh, checkpoint epoch 17

| Split | Full mAP50, 10 lớp | Full mAP50, cùng lớp sạch | Clean mAP50 | Clean macro P | Clean macro R |
|---|---:|---:|---:|---:|---:|
| val | 71.13% | 78.23% | 75.07% | 72.07% | 75.50% |
| test | 73.69% | 90.13% | 83.07% | 97.10% | 68.85% |

Clean có **208 ảnh val / 149 ảnh test**, tương ứng **188 / 152 bbox**. Val sạch có 8 lớp biển; test sạch chỉ 6 lớp **0,2,3,4,7,8** (thiếu cấm rẽ trái, vòng xuyến, tốc độ 40, đi chậm). **83,07% clean test không chứng minh đạt mục tiêu ≥75% trên đủ 10 lớp.** Trên đúng 6 lớp đó, full test đạt 90,13%, clean giảm khoảng 7,06 pp — phân tích theo lớp cho thấy `5/6` lớp thực tế tăng mAP50 do tập sạch loại gần hết `vn_dashcam` (biển nhỏ/khó) và lệch về `roboflow_vn` (`15/17` nhóm cảnh), còn toàn bộ mức giảm `-7,06 pp` đến từ riêng lớp `4` (`cam_xe_mo_to`, `12` bbox trên `1` nhóm cảnh) sập từ `81,07% → 13,71%` (Recall `8,3%`). Không kết luận model tốt hơn khi chỉ nhìn 83,07% > 73,69%; mẫu/lớp đánh giá đã đổi.

## YOLO trên bốn kịch bản thời tiết tổng hợp

| Kịch bản | Full test mAP50 (327 ảnh) | Full cùng lớp sạch | Clean test mAP50 (149 ảnh) | Clean P | Clean R |
|---|---:|---:|---:|---:|---:|
| rain (RGB, chạy lại 17/12) | 47.28% | 64.71% | 67.03% | 79.15% | 51.77% |
| motion_blur | 36.54% | 46.61% | 37.95% | 62.28% | 25.40% |
| occlusion | 43.54% | 62.59% | 55.26% | 90.00% | 34.38% |
| night | 57.13% | 75.22% | 71.37% | 95.84% | 60.75% |

Ảnh thời tiết **tạo mới trong RAM từ đúng 327 ảnh test Dataset v3**, seed 42, dùng `02_augmentation/augment_weather.py`; không sửa dataset gốc, không tải ảnh mới và không train bằng test. Không dùng lại bộ weather v2 vì chỉ 275/327 ảnh nguồn khớp split v3. Không nén JPEG lại nên đây là stress test in-memory, không so trực tiếp với benchmark weather JPEG cũ. Bbox đánh giá giữ nguyên; chỉ clamp sai số biên ≤1e-6 và inset 1e-7 khi gọi Albumentations. Mức che mỗi bbox được validator kiểm tra. Ảnh tổng hợp từ test không phải quan sát thời tiết/camera độc lập. **Cập nhật 17/12:** đã chạy lại riêng rain với BGR→RGB→BGR; full mAP50 47,28%, full cùng 6 lớp 64,71%, clean 67,03%. Giữ epoch 17/conf 0,531. Kết quả cũ 45,68% được giữ riêng trong `../final_review_20261217/rain_before_rgb_fix.json` để truy vết.

## Truy vết và giới hạn

- `protocol.json`: SHA256 clean lists, checkpoint, kiểm tra toàn bộ 1.964 ảnh/nhãn val/test theo fingerprint lưu trước train.
- `roi_clean_metrics.json`, `yolo_clean_metrics.json`, `yolo_weather_metrics.json`, `summary.csv`: đầy đủ số mẫu, lớp thiếu, recall từng lớp và số nhóm cảnh. File JSON từng detector kèm `confusion_matrix.csv` (đường dẫn tương đối POSIX).
- Mỗi lớp sạch chỉ 1–4 nhóm cảnh; val sạch vốn đã tham gia chọn checkpoint. Chưa kiểm chứng trùng nguồn pretrain VR-TSD. Không gọi đây là holdout độc lập hoặc khẳng định số giảm chỉ do rò rỉ: phân bố lớp/cảnh cũng thay đổi.
- ROI test sạch giảm FP32→INT8: Top-1 **71,06%→68,09%**, F1 **70,55%→66,32%**. Báo cáo trung thực; chưa tự ý QAT/train model mới trước hạn khóa demo.
- Theo Issue #28: demo chính **ROI 11 lớp INT8**; YOLO là đối chứng GPU/Edge mạnh, ESPDet tạm gác. **Không có số đo bo ROI mới** nên chưa đánh dấu verified, không tự tuyên bố FPS/RAM/soak đạt.
- Phần Trung hoàn tất chấm lại; nguyên nhân chênh CSV INT8 với báo cáo S8 đã được làm rõ ở commit `1817477` / PR #26 (Sơn chỉ cần ghi nhận khi chốt bảng tổng hợp); còn chờ Duy gửi đo bo để Hôn/Khang/Sơn đóng slide và báo cáo cuối.

## Chạy lại

Cần dataset v3, cached predictions/checkpoint epoch 17 từ lần bàn giao và dependencies Albumentations 2.x. Chạy từ root repo:

```powershell
python 03_models_benchmark/detection/evaluate_clean_weather.py --assets-root PATH_TO_TRAINING_WORKSPACE --output runs/issue25_clean_weather
# Chỉ chấm lại tập sạch, không chạy inference thời tiết:
python 03_models_benchmark/detection/evaluate_clean_weather.py --assets-root PATH_TO_TRAINING_WORKSPACE --output runs/issue25_clean_weather --skip-weather
```

Script đọc CSV FP32/INT8 và clean lists từ repo đang chạy; dùng ảnh/cache/checkpoint trong `--assets-root`. Mặc định không tune lại bất kỳ tham số nào. Không commit weights, ảnh hoặc predictions JSONL lớn.
