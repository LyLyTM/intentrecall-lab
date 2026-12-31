"""Kiểm chứng số liệu abstract IntentRecall (arXiv:2612.44021).

Abstract in đúng hai con số kết quả: success rate hơn baseline tốt nhất
được đánh giá "over 26 percentage points" trong mô phỏng và "15" trong
thử nghiệm đời thật, mô hình khoảng 1B tham số, "real-time". Không in
success tuyệt đối, danh tính/số baseline, số lượt thử, định nghĩa
success, số môi trường, CI, độ trễ/phần cứng.

Lab quy đổi hai con số đó thành hệ quả kiểm tra được bằng Fraction.
"""
from fractions import Fraction as F
from math import comb, sqrt

SIM_GAP_PP = F(26)    # "over 26" -> cận dưới, không phải giá trị
REAL_GAP_PP = F(15)   # "15": phạm vi của "over" không rõ


def failure_cut(gap_pp: F, baseline_pct: F) -> F:
    """Tỉ lệ thất bại của baseline bị cắt bởi gap (phần trăm)."""
    return gap_pp / (F(100) - baseline_pct) * 100


def success_ratio(gap_pp: F, baseline_pct: F) -> F:
    return (baseline_pct + gap_pp) / baseline_pct


def max_baseline(gap_pp: F) -> F:
    """Baseline tối đa còn khả thi nếu success bị chặn ở 100%."""
    return F(100) - gap_pp


def proposed_drop_sim_to_real(baseline_sim: F, baseline_real: F) -> F:
    """Chênh success của chính IntentRecall sim trừ real, theo hai baseline.

    = (b_sim + 26) - (b_real + 15) = 11 + b_sim - b_real. Dấu phụ thuộc
    hai baseline không in, nên 'khoảng cách sim-to-real' không khôi phục
    được từ hai gap.
    """
    return (baseline_sim + SIM_GAP_PP) - (baseline_real + REAL_GAP_PP)


def min_trials_exact_gap(gap_pp: F) -> tuple[int, int]:
    """n lượt thử chung nhỏ nhất để chênh đếm nhị phân đúng bằng gap."""
    for n in range(1, 10000):
        for k in range(n + 1):
            if F(k, n) * 100 == gap_pp:
                return n, k
    raise ValueError(gap_pp)


def mcnemar_one_sided(wins: int, losses: int) -> F:
    n = wins + losses
    return F(sum(comb(n, k) for k in range(wins, n + 1)), 2 ** n)


def paired_trials_needed(gap_pp: F, discordant: float, z: float = 1.96) -> float:
    """n ghép cặp xấp xỉ cho McNemar đạt z, theo tỉ lệ discordant giả định."""
    g = float(gap_pp) / 100
    return z * z * (discordant - g * g) / (g * g)


def mean_gap_masking(k_env: int, big_gain: F, mean_gap: F) -> F:
    """Gain của các môi trường còn lại nếu 2 môi trường gánh big_gain.

    Trả về gain chung của k-2 môi trường còn lại để mean đúng mean_gap;
    âm nghĩa là đa số môi trường thua mà headline vẫn đúng.
    """
    return (mean_gap * k_env - 2 * big_gain) / (k_env - 2)


def sign_p_all_win(k: int) -> F:
    return F(1, 2 ** k)


def weight_memory_gb(params_b: F, bytes_per_param: F) -> F:
    return params_b * bytes_per_param
