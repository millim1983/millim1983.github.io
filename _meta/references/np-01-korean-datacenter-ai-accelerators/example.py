# np-01 derived values. All inputs are vendor/MLCommons published numbers (see evidence.md).
# Deterministic arithmetic only (no randomness, seed not needed).

cards = {
    # name: (dense INT8 TOPS, dense FP8 TFLOPS, dense BF16/FP16 TFLOPS, power W, mem GB, BW GB/s)
    "RNGD":     (512,    512,   256,     180, 48,  1500),
    "ATOM":     (128,    None,  32,      85,  16,  256),
    "ATOM-Max": (512,    None,  128,     350, 64,  1024),
    "Rebel100": (None,   2048,  1024,    600, 144, 4800),
    "L4":       (485/2,  485/2, 242/2,   72,  24,  300),   # page values are with sparsity, half without
    "L40S":     (733,    733,   362.05,  350, 48,  864),
}

def r(x, n=2):
    return None if x is None else round(x, n)

print("== per-watt (dense) and ops per byte")
for k, (i8, f8, f16, w, mem, bw) in cards.items():
    i8w = r(i8 / w) if i8 else None
    f8w = r(f8 / w) if f8 else None
    f16w = r(f16 / w)
    low = i8 if i8 else f8
    opb = r(low * 1e12 / (bw * 1e9), 0)
    print(f"{k:9s} INT8/W={i8w} FP8/W={f8w} BF16/W={f16w} ops/byte(8bit)={opb}")

print("== decode upper bound, batch 1, assume 8e9 params x 8bit = 8 GB weights read per token")
w_bytes = 8e9 * 8 / 8
for k, v in cards.items():
    bw = v[5]
    print(f"{k:9s} {r(bw*1e9 / w_bytes, 1)} tok/s, fits 70B@8bit single card: {v[4] >= 70}")

print("== MLPerf v3.0 closed edge, ResNet50 / BERT-99")
atom_off, l4_off = 7245.87, 13157.8
atom_p90, l4_p90 = 238829e-6, 361584e-6     # ms
atom_bert, l4_bert = 4297295e-6, 2528070e-6  # ms
print("ResNet50 Offline L4/ATOM =", r(l4_off/atom_off))
print("ResNet50 SS p90 ms ATOM, L4 =", r(atom_p90, 3), r(l4_p90, 3), "L4/ATOM =", r(l4_p90/atom_p90))
print("BERT-99 SS p90 ms ATOM, L4 =", r(atom_bert, 2), r(l4_bert, 2), "ATOM/L4 =", r(atom_bert/l4_bert))
atom_max, atom_p50 = 4815891, 236061
l4_max, l4_p50 = 1863320, 355254
print("max/p50 ATOM, L4 =", r(atom_max/atom_p50, 1), r(l4_max/l4_p50, 1))
print("p99/p50 ATOM, L4 =", r(255064/236061, 3), r(367294/355254, 3))

print("== Furiosa Qwen3-32B point")
print("779 tok/s/kW / 37 tok/s/user =", r(779/37, 1), "users/kW (page: 21.3)")
print("RNGD 4 cards HBM =", 4*48, "GB; 236B x 8bit =", 236, "GB")
print("L40S MLPerf v4.0 gptj Offline 8 GPUs:", 94.5702)
