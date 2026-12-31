# intentrecall-lab — kiểm chứng số liệu abstract IntentRecall

Kiểm chứng độc lập con số trong abstract của **IntentRecall: Grounding
Instructions in Pixels and Paths through Revisable Memory** (Amirreza
Payandeh, Alexandyr T Card, Anuj Pokhrel, Mohammad Safwan Mondal, Soren
Pirk, Xuesu Xiao, [arXiv:2612.44021](https://arxiv.org/abs/2612.44021),
nộp 27/12/2026). Lab không chạy lại hệ gốc; nó quy đổi chính con số
abstract đã in thành hệ quả kiểm tra được, bằng thư viện chuẩn Python
thuần (`Fraction` cho số hữu tỉ chính xác).

## Số liệu abstract đã in

- Ý tưởng: điều hướng embodied theo chỉ dẫn; grounding không gian theo
  chỉ dẫn kết hợp bộ nhớ sửa hồi tố (pose-aware gated memory sửa đặc
  trưng lịch sử theo bằng chứng thị giác mới và chuyển động tương đối),
  heatmap giám sát trong không gian ảnh điều kiện hóa flow-matching
  action expert sinh quỹ đạo, encoder ảnh nhẹ cho quan sát mới.
- Kết quả: mô hình khoảng 1B tham số, "real-time navigation", success
  rate hơn baseline tốt nhất được đánh giá **hơn 26 điểm phần trăm
  trong mô phỏng và 15 trong thử nghiệm đời thật**.
- Abstract không in: success tuyệt đối của IntentRecall và baseline ở
  cả hai phía, danh tính/số baseline được đánh giá (baseline tốt nhất
  ở sim và real có cùng một hệ không), số lượt thử sim/real, định
  nghĩa success (ngưỡng khoảng cách, giới hạn bước/thời gian), số môi
  trường/chỉ dẫn, SPL hay hiệu quả đường đi, va chạm, độ trễ/FPS/phần
  cứng cho "real-time", kích thước baseline, CI/lặp lại. Phạm vi của
  "over" cũng không rõ: chỉ áp cho 26, hay cả 15.

## Phát hiện chính

1. **Hai gap không có nền thì không định cỡ được, và chúng là hai loại
   khác nhau.** Sim là cận dưới ("over 26"): baseline sim phải dưới
   74% thì headline mới khả thi trên thang chặn 100, và gap thật có
   thể là 26,01 hay 60 điểm. Real là "15" nguyên: nếu làm tròn, gap
   thật trong [14,5; 15,5). Cùng gap sim cắt hơn 32,5% thất bại tại
   baseline 20% nhưng hơn 65,0% tại baseline 60% (tỉ lệ success 2,30x
   so 1,43x); gap real 15 cắt 18,75% thất bại tại baseline 20% nhưng
   75,00% tại baseline 80% (1,75x so 1,19x). Không nền, không biết
   đây là bước nhảy từ yếu lên trung bình hay từ mạnh lên gần trần.
2. **"Khoảng cách sim-to-real" không khôi phục được từ hai gap.** Gap
   thu hẹp 26 → 15 (còn 57,7%) trông như suy giảm khi ra đời thật,
   nhưng chênh success của chính IntentRecall là 11 + baseline_sim −
   baseline_real: +41 điểm nếu baseline 60% sim / 30% real, +11 nếu
   hai baseline bằng nhau, và **−19 (real cao hơn sim)** nếu baseline
   30% sim / 60% real. Cả ba đều khớp nguyên văn abstract. Hai gap đo
   so với hai đối thủ có thể khác nhau, trên hai phân phối nhiệm vụ
   khác nhau; hiệu của chúng không phải độ suy giảm của hệ.
3. **Số lượt thử đời thật quyết định tất cả mà abstract để trống.**
   Nếu success nhị phân và hai phía cùng n, gap đúng 15 điểm cần n là
   bội của 20, nhỏ nhất n=20 với đúng 3 lượt thắng ròng. McNemar một
   phía: 3/0 cho p=0,125; n=40 thắng ròng 6 cho p=0,0156 nếu 6/0
   nhưng p=0,0547 nếu 8/2. Xấp xỉ z=1,96 cho gap 15 điểm cần khoảng
   30/47/82 lượt ghép cặp tại tỉ lệ discordant 20/30/50%. Thử nghiệm
   robot đời thật thường ở vùng n nhỏ này, nên headline real có thể
   từ rất chắc tới chưa phân biệt được với nhiễu — abstract không cho
   biết đang ở đâu. Phía sim gap 26 điểm chỉ cần khoảng 13–25 lượt
   ghép cặp, nhưng n sim cũng không in.
4. **"Best evaluated baseline" là đối thủ không tên, có thể đổi phía.**
   Chọn baseline mạnh nhất là cách so sánh bảo thủ, nhưng số baseline
   được đánh giá không in, và baseline tốt nhất trong sim chưa chắc
   là baseline tốt nhất đời thật — hai headline có thể đo so với hai
   hệ khác nhau. Nếu baseline được chọn theo chính các lượt thử đã
   báo cáo, ước lượng của nó thiên lệch lên (winner's curse) và gap
   bị đánh giá thấp; nếu baseline yếu vì không được tinh chỉnh cho
   môi trường này, gap bị thổi phồng. Abstract không cho cách nào
   phân biệt.
5. **Mean qua môi trường/chỉ dẫn không rõ số lượng có thể che đa số
   âm.** Nếu gap sim là trung bình qua 5 môi trường với 2 nơi +80
   điểm, 3 nơi còn lại −10 điểm mỗi nơi vẫn cho mean đúng +26 — đa
   số môi trường thua mà headline vẫn đúng. Sign test thắng tuyệt đối
   cần ít nhất 5 môi trường mới p<0,05 (4/4 cho p=0,0625), mà số môi
   trường không in và các môi trường chung một hệ nên độc lập là cận
   lạc quan.
6. **"Khoảng 1B tham số" và "real-time" không có điều kiện đo.** Làm
   tròn một chữ số có nghĩa, "khoảng 1B" bao phủ 0,5–1,5B: bộ nhớ
   trọng số FP16 từ 1,0 tới 3,0 GB (INT8 0,5–1,5 GB), chưa tính
   KV/activation và encoder. Không độ trễ, FPS, phần cứng, và không
   kích thước baseline, nên không tách được đóng góp của kiến trúc bộ
   nhớ sửa hồi tố khỏi quy mô mô hình, và "real-time" không kiểm
   chứng được. Success cũng không kèm SPL/đường đi/va chạm: tới đích
   nhiều hơn nhưng đường dài hơn hay va chạm nhiều hơn vẫn khớp
   nguyên văn.

## Chạy

```bash
python3 -m unittest -v   # 14 test
python3 benchmark.py     # 6 bảng số liệu
```

## English summary

Independent audit of the IntentRecall abstract (arXiv:2612.44021),
which reports success rate over 26 percentage points above the best
evaluated baseline in simulation and 15 in real-world trials, at
roughly 1B parameters, with no absolute success rates, baseline
identities, trial counts, success definition, or latency conditions.
Exact-rational checks show: the simulation gap is only a lower bound
(baseline must be under 74%); the apparent sim-to-real shrinkage
26 → 15 does not determine the system's own drop (11 + baseline_sim −
baseline_real, which can be negative); an exact 15-point real-world
gap needs a trial count that is a multiple of 20 (3 net wins at
n=20, McNemar p=0,125); a mean +26 can hide a majority of negative
environments; and "approximately 1B / real-time" spans 1,0–3,0 GB of
FP16 weights with no measured latency.
