"""Wu 2026 (zenodo 20363751) Data.npy (8,8,5,4,64,5000) probe: per index of dim 1, spectral band occupancy (in FFT bins),
mean/std/frac_pos/skew; infer sampling rate from band edges if dim1 = 8 filter bands (theta..broadband). Labels table."""
import numpy as np, json
R = "/voyager/ceph/groups/sdp190/bpinto/ieeg-nemar-20261001"
a = np.load(f"{R}/work/find9/lit/wu2026-ecog-glioma/files/Data.npy", mmap_mode="r")
lab = np.load(f"{R}/work/find9/lit/wu2026-ecog-glioma/files/Label.npy")
print("label unique", np.unique(lab).tolist())
print("label[0,0]", lab[0, 0].tolist()); print("label[0,:,0,0]", lab[0, :, 0, 0].tolist()); print("label[:,0,0,0]", lab[:, 0, 0, 0].tolist())
N = a.shape[-1]
for j in range(a.shape[1]):
    x = np.asarray(a[0, j, 0, 0], dtype=float)  # 64 x 5000
    x = x - x.mean(1, keepdims=True)
    P = (np.abs(np.fft.rfft(x, axis=1)) ** 2).mean(0)
    c = np.cumsum(P) / P.sum()
    lo, med, hi = [int(np.searchsorted(c, q)) for q in (0.05, 0.5, 0.95)]
    s = np.asarray(a[0, j, 0, 0], dtype=float)
    print(json.dumps(dict(dim1=j, bins_5_50_95=[lo, med, hi], peak_bin=int(np.argmax(P[1:]) + 1), mean=float(s.mean()), std=float(s.std()),
                          frac_pos=float((s > 0).mean()), skew=float(np.median(((s - s.mean(1, keepdims=True)) ** 3).mean(1) / s.std(1) ** 3)))))
# identical across subjects? compare subject 0 vs 1 and dim1 slices correlation
x7 = np.asarray(a[0, 7, 0, 0], float).ravel(); 
for j in range(7):
    print("corr dim1", j, "vs 7:", float(np.corrcoef(np.asarray(a[0, j, 0, 0], float).ravel(), x7)[0, 1]))
# sum of bands 0..6 vs 7 (if filter bank partitions 4-140)
sm = sum(np.asarray(a[0, j, 0, 0], float) for j in range(7)).ravel()
print("corr sum(0..6) vs 7:", float(np.corrcoef(sm, x7)[0, 1]))
print("all-subject stats", [dict(sub=i, std=float(np.asarray(a[i, 7, 0, 0], float).std()), zero_ch=int((np.asarray(a[i, 7, 0, 0], float).std(1) == 0).sum())) for i in range(8)])
