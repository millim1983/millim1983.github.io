# -*- coding: utf-8 -*-
"""r-05 example: IoU sensitivity of small boxes and COCO-style AP.

All inputs are assumed values (synthetic). No dataset is used.
Run: python -X utf8 example.py
"""
import numpy as np

SEED = 42
IOU_THRS = np.linspace(0.5, 0.95, 10)      # COCO: .50:.05:.95
REC_THRS = np.linspace(0.0, 1.0, 101)      # COCO: 101 recall points


def iou_shift(s, dx, dy):
    """IoU of two s x s boxes, one shifted by (dx, dy) pixels."""
    iw = np.clip(s - np.abs(dx), 0, None)
    ih = np.clip(s - np.abs(dy), 0, None)
    inter = iw * ih
    return inter / (2.0 * s * s - inter)


def ap_101(scores, is_tp, n_gt):
    """AP at one IoU threshold, 101-point interpolation as in pycocotools."""
    order = np.argsort(-scores, kind="mergesort")
    tp = np.cumsum(is_tp[order])
    fp = np.cumsum(~is_tp[order])
    rc = tp / n_gt
    pr = tp / (tp + fp)
    for i in range(len(pr) - 1, 0, -1):      # make precision non-increasing
        if pr[i] > pr[i - 1]:
            pr[i - 1] = pr[i]
    inds = np.searchsorted(rc, REC_THRS, side="left")
    q = np.zeros(len(REC_THRS))
    ok = inds < len(pr)
    q[ok] = pr[inds[ok]]
    return q.mean()


def simulate(s, sigma, rng, n_gt=2000, n_fp=400):
    """One detection per GT with centre error N(0, sigma^2) per axis,
    plus n_fp background detections. Scores do not depend on the error."""
    dx = rng.normal(0.0, sigma, n_gt)
    dy = rng.normal(0.0, sigma, n_gt)
    iou = iou_shift(s, dx, dy)
    scores = np.concatenate([rng.uniform(0.3, 1.0, n_gt),
                             rng.uniform(0.0, 0.6, n_fp)])
    aps = []
    for t in IOU_THRS:
        is_tp = np.concatenate([iou >= t, np.zeros(n_fp, dtype=bool)])
        aps.append(ap_101(scores, is_tp, n_gt))
    aps = np.array(aps)
    return aps.mean(), aps[0], aps[5], float(np.mean(iou))


print("[A] IoU after a diagonal shift (dx = dy = d), same-size boxes")
for s in (20, 40, 70):
    print("  s=%2d  d=6: %.3f   d=12: %.3f" % (s, iou_shift(s, 6, 6), iou_shift(s, 12, 12)))

print("[B] largest diagonal shift d that still passes an IoU threshold")
print("  size   IoU>=0.50   IoU>=0.75   IoU>=0.95")
for s in (12, 20, 32, 64, 96):
    row = [s * (1.0 - np.sqrt(2.0 * t / (1.0 + t))) for t in (0.5, 0.75, 0.95)]
    print("  %4d   %6.2f px   %6.2f px   %6.2f px" % (s, *row))

print("[C] same pixel error for every size (sigma in px)")
print("  sigma size    AP    AP50   AP75  meanIoU")
for sigma in (1.0, 2.0, 4.0):
    rng = np.random.default_rng(SEED)
    for s in (16, 32, 64, 128):
        ap, ap50, ap75, miou = simulate(s, sigma, rng)
        print("  %4.1f  %4d  %.3f  %.3f  %.3f  %.3f" % (sigma, s, ap, ap50, ap75, miou))

print("[D] error proportional to size (sigma = 0.06 * size)")
print("  size sigma    AP    AP50   AP75  meanIoU")
rng = np.random.default_rng(SEED)
for s in (16, 32, 64, 128):
    ap, ap50, ap75, miou = simulate(s, 0.06 * s, rng)
    print("  %4d %5.2f  %.3f  %.3f  %.3f  %.3f" % (s, 0.06 * s, ap, ap50, ap75, miou))

print("numpy", np.__version__)
