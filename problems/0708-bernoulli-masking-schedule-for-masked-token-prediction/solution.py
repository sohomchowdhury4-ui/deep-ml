import numpy as np

def bernoulli_mask_schedule(seq_len: int, t: float, schedule: str, seed: int) -> list:
    if schedule == 'linear':
        p = t 
    elif schedule == 'cosine':
        p = 1 - np.cos(np.pi*t / 2)
    else :
        raise ValueError('Invalid schedule')
    p = np.clip(p, 0, 1)
    np.random.seed(seed)
    random_numbers = np.random.rand(seq_len)
    mask = (random_numbers<p).astype(int)
    return mask.tolist()