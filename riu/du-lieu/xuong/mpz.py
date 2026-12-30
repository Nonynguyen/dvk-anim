import mediapipe as mp, numpy as np, time
from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as v
o = v.PoseLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='pose_heavy.task'), running_mode=v.RunningMode.IMAGE, min_pose_detection_confidence=.15, min_pose_presence_confidence=.15); d = v.PoseLandmarker.create_from_options(o); A, W = [], []; t0 = time.time()
for i in range(24, 232):
    r = d.detect(mp.Image.create_from_file(f'f/{i:03d}.jpg'))
    if r.pose_landmarks: A.append([(p.x, p.y, p.visibility) for p in r.pose_landmarks[0]]); W.append([(p.x, p.y, p.z) for p in r.pose_world_landmarks[0]])
    else: A.append(np.full((33, 3), np.nan)); W.append(np.full((33, 3), np.nan))
A = np.array(A); np.savez('mp.npz', a=A, w=np.array(W)); print('MP', round(time.time() - t0), 's thieu', int(np.isnan(A[:, 0, 0]).sum()), 'thay', np.nanmean(A[..., 2]).round(2))
