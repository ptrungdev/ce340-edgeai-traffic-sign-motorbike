# Trung — rà soát số liệu và bàn giao cuối ngày 17/12/2026

Đã hoàn thành phần đối chiếu số liệu AI theo kế hoạch hạn 18–19/12, chạy lại mưa sau sửa màu, đồng bộ tài liệu và chuẩn bị lời trình bày/vấn đáp. Giữ model S8 cho demo theo quyết định A/B của nhóm; không train model mới, không chỉnh ngưỡng theo test.

## Số liệu chốt và nguồn

| Chỉ số | Số chốt | Nguồn kiểm tra |
|---|---|---|
| ROI FP32 full test, 602 crop / 11 lớp | Top-1 81,89%, F1 77,37% | `roi_classifier/roi_classifier_metrics.json`, CSV dự đoán |
| ROI FP32 clean test, 235 crop / 7 lớp | Top-1 71,06%, F1 70,55% | Chấm lại CSV; khớp `issue25_clean_weather/roi_clean_metrics.json` |
| ROI INT8 clean test, cùng 235 crop | Top-1 68,09%, F1 66,32% | Cùng CSV INT8 đã đóng băng, làm tròn khớp firmware |
| YOLO full test, 327 ảnh / 10 lớp | mAP50 73,69%, macro P 85,23%, R 59,60% | `week8_vr_tsd/vr_tsd_finetuned_v3/test/benchmark_metrics.json` |
| YOLO clean test, 149 ảnh / 6 lớp | mAP50 83,07%; full cùng 6 lớp 90,13% | Chấm lại cache đã xác minh dataset SHA256 |
| YOLO rain chạy lại, 327 ảnh | mAP50 **47,28%** | `rain_rerun_20261217.json`, BGR→RGB→BGR |
| YOLO rain clean, 149 ảnh / 6 lớp | mAP50 **67,03%** | Cùng lần chạy, epoch 17 / conf 0,531 |
| Motion blur / occlusion / night full | 36,54% / 43,54% / 57,13% | Giữ nguyên kết quả 11/12; ba phép biến đổi đối xứng kênh màu |
| ROI model S8 trên bo 12/12 | Invoke 283,63 ms; pipeline B 301,72 ms / 3,3 FPS | `bench_roi11_run1.csv`, không phải số đo firmware sau PR #32 |
| Soak ROI 12/12 | 1.800 s, 178 mốc, 0 lỗi / không reset | `bench_roi11_soak30m.csv`, thiếu 2 mốc Serial; không tự coi đủ 180 mốc |
| External jbfbz | 93/113 crop biển đúng; nền báo nhầm 25/239 | Đếm lại `external_jbfbz/predictions.csv`; chỉ 3 lớp biển, đã auto-contrast |

Các đường dẫn ngắn trong bảng tính từ `03_models_benchmark/comparison/` trừ bảng ROI tại `03_models_benchmark/roi_classifier/`, log bo tại `05_firmware_esp32s3/mock_inference_test/results/`.

## Chênh lệch đã xử lý

1. **Mưa:** số cũ 45,68% full / 66,23% clean dùng BGR trực tiếp. Đã chạy lại đúng RGB, 327 ảnh test v3 tổng hợp trong RAM, giữ epoch 17/conf 0,531, kiểm tra 1.964 SHA256 ảnh/nhãn và clean lists. Số mới 47,28% / 67,03%. Bản cũ được lưu riêng `rain_before_rgb_fix.json`, không xóa dấu vết.
2. **INT8 S8 và CSV:** giữ cả hai pipeline có nhãn rõ. S8 báo cáo test 77,57% Top-1 / 71,89% F1; CSV dùng cho tập sạch là 77,74% / 72,56%. Khác preprocessing/làm tròn đã có giải thích tại `1817477`/PR #26. Không trộn hai bộ số để tính delta. Kết quả chấm lại full/clean khớp nguồn tới sai số <1e-12.
3. **Nguồn thực thi YOLO:** slide 9 được chỉnh để ghi riêng VR-TSD dùng PyTorch 2.15 / Ultralytics 8.4.215 trên CPU, thay dòng môi trường chung RTX/Colab có thể gây hiểu nhầm là phép train này chạy GPU.
4. **Truy vết bo:** bảng truy vết ghi S8 đã xác minh theo log 12/12, đồng thời ghi rõ chưa phải phép đo firmware sau PR #32. Không tự sửa metadata hoặc FPS cho một bản firmware chưa có log tương ứng.
5. **Tài liệu:** cập nhật rain trong Word, biểu đồ, PDF nộp và bản sao mã nguồn; PowerPoint/PDF slide cập nhật provenance môi trường. Xem `document_changes.json`. Máy không có Office/LibreOffice renderer; PDF được sửa chính xác vùng chữ/ảnh liên quan, giữ số trang (báo cáo 29, slide 16), render các trang thay đổi để kiểm tra trực quan.

## Kết luận được phép trình bày

- Chưa đạt mAP50 75% trên đủ 10 lớp, chưa đạt Top-1/Macro-F1 85% của ROI, chưa đạt tốc độ mục tiêu theo log S8 12/12. Clean YOLO 83,07% thiếu 4 lớp nên không thay kết luận này.
- So full/clean Macro-F1 phải cùng danh sách lớp; còn phân bố cảnh khác nhau và mỗi lớp sạch ít nhóm, không khẳng định toàn bộ mức giảm là tác động thuần của rò rỉ.
- ROI chỉ phân loại crop. Demo là ROI có kiểm soát; chưa có bằng chứng tự tìm biển ngoài đường. Chỉ số crop không phải tỷ lệ cảnh báo đúng của hệ thống.
- Dòng điện, log firmware mới và video demo thuộc phần Duy/nhóm phần cứng. Phần này chưa có đủ bằng chứng thì giữ “chưa đo/chờ”, không hoàn tất thay người khác.
- Tài liệu vấn đáp đã sẵn sàng tại `06_reports_slides/ghi_chu_van_dap_mo_hinh.md`. Việc diễn tập 21–22/12 và bảo vệ 23/12 cần bạn tham gia trực tiếp.

## Chạy lại và kiểm tra

```powershell
python 03_models_benchmark/detection/evaluate_clean_weather.py --assets-root PATH_TO_TRAINING_WORKSPACE --output runs/final_ai_audit_20261217 --weather-scenarios rain
python -m pytest 03_models_benchmark/tests -q
python 06_reports_slides/verify_final_ai_review.py
```

Cần đúng dataset v3, cache dự đoán và checkpoint bàn giao trước đó. Dependencies Albumentations 2.x có thể lấy từ môi trường sẵn có qua `--weather-site-packages`; không sửa hoặc ghi đè dữ liệu train/test. Trọng số và ảnh không commit. `metric_audit.json` ghi hash, split, số mẫu và kết quả đối chiếu; `SHA256SUMS.txt` trong thư mục nộp dùng xác nhận các tệp bàn giao.

## Nội dung xác nhận gửi Hôn

Em đã hoàn tất rà số liệu AI theo artefact nguồn và cập nhật rain RGB 17/12: full mAP50 47,28%, clean 67,03%. Các số ROI/YOLO sạch khớp nguồn, giữ nguyên checkpoint/ngưỡng; chênh INT8 S8/CSV là hai pipeline preprocessing có ghi chú. Báo cáo, slide, PDF, biểu đồ và bản mã nguồn nộp đã đồng bộ; có ghi chú nói slide 10 và Q&A. Vẫn giữ S8 demo, không đổi model. Nhờ anh review PR; phần diễn tập em thực hiện cùng nhóm 21–22/12.
