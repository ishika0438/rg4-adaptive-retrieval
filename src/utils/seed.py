import os
import random

import numpy as np


def set_seed(seed: int) -> None:
    """Fix every RNG we use. Call once at the start of each run."""
    random.seed(seed)
    np.random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    try:  # torch is optional until the real pipeline is added
        import torch

        torch.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass
