import random

from .base import Result, Strategy


class DummyStrategy(Strategy):
    """Smoke-test only: picks a random action, returns an empty answer."""

    name = "dummy"

    def __init__(self, cfg, seed):
        super().__init__(cfg, seed)
        self.rng = random.Random(seed)

    def answer(self, question, lang="en"):
        action = self.rng.choice(["no_retrieval", "single_step", "multi_step"])
        calls = {"no_retrieval": 0, "single_step": 1, "multi_step": 3}[action]
        return Result(prediction="", retrieval_calls=calls, strategy=action)
