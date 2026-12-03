"""Generate synthetic crypto operations with a risk label per user.

Output: data/operations.csv with columns
    user_id, date, type (buy|sell), asset, amount, price, risk (0|1)
"""
import numpy as np
import pandas as pd

THRESHOLD = 1000  # TODO: choose the threshold (in EUR) just below which sales are split
N_USERS = 500
SEED = 42


def normal_user(user_id, rng):
    # TODO
    ...


def splitter_user(user_id, rng):
    # TODO
    ...


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    # TODO: create users (e.g. 90% normal, 10% splitters), join them and save to data/operations.csv
