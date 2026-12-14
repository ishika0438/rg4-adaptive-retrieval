from dataclasses import dataclass


@dataclass
class Result:
    prediction: str
    retrieval_calls: int
    strategy: str  # action actually taken: no_retrieval | single_step | multi_step


class Strategy:
    """Every baseline and, later, every router implements this one method,
    so all methods are timed and logged identically."""

    name = "base"

    def __init__(self, cfg: dict, seed: int):
        self.cfg, self.seed = cfg, seed

    def answer(self, question: str, lang: str = "en") -> Result:
        raise NotImplementedError
