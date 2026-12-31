from fractions import Fraction as F

from intentrecall_lab import (
    REAL_GAP_PP, SIM_GAP_PP, failure_cut, mcnemar_one_sided,
    mean_gap_masking, paired_trials_needed, proposed_drop_sim_to_real,
    sign_p_all_win, success_ratio,
)

print("Bảng 1: gap theo baseline giả định (sim là cận dưới 'over 26')")
for b in (20, 40, 60):
    print(f"  sim baseline {b}%: success >{b+26}%, cắt >{float(failure_cut(SIM_GAP_PP, F(b))):.1f}% "
          f"thất bại, tỉ lệ >{float(success_ratio(SIM_GAP_PP, F(b))):.2f}x")
for b in (20, 40, 60, 80):
    print(f"  real baseline {b}%: success {b+15}%, cắt {float(failure_cut(REAL_GAP_PP, F(b))):.2f}% "
          f"thất bại, tỉ lệ {float(success_ratio(REAL_GAP_PP, F(b))):.3f}x")

print("Bảng 2: chênh success của chính IntentRecall sim-real theo hai baseline")
for bs, br in [(60, 30), (40, 40), (30, 60)]:
    print(f"  baseline sim {bs}%, real {br}%: chênh {proposed_drop_sim_to_real(F(bs), F(br))} điểm")

print("Bảng 3: lượt thử đời thật và McNemar một phía (gap đúng 15 điểm)")
for n, w, l in [(20, 3, 0), (40, 6, 0), (40, 8, 2), (60, 12, 3)]:
    print(f"  n={n} thắng/thua discordant {w}/{l}: p={float(mcnemar_one_sided(w, l)):.4f}")

print("Bảng 4: n ghép cặp cần cho z=1,96 theo tỉ lệ discordant")
for name, gap in [("sim 26", SIM_GAP_PP), ("real 15", REAL_GAP_PP)]:
    row = ", ".join(f"{d}: {paired_trials_needed(gap, d):.1f}" for d in (0.2, 0.3, 0.5))
    print(f"  {name} điểm -> {row}")

print("Bảng 5: mean +26 che đa số âm / sign test theo số môi trường")
print(f"  5 môi trường, 2 nơi +80: 3 nơi còn lại {mean_gap_masking(5, F(80), SIM_GAP_PP)} điểm")
for k in (2, 3, 4, 5):
    print(f"  thắng tuyệt đối {k}/{k} môi trường: sign p={float(sign_p_all_win(k)):.4f}")

print("Bảng 6: 'khoảng 1B tham số' và bộ nhớ trọng số")
for p in ("0,5", "1,0", "1,5"):
    v = float(p.replace(",", "."))
    print(f"  {p}B: FP16 {2*v:.1f} GB, INT8 {v:.1f} GB (chưa tính KV/activation)")
