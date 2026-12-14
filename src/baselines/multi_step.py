from .base import Result, Strategy


class MultiStepStrategy(Strategy):
    name = "multi_step"

    def __init__(self, cfg, seed):
        super().__init__(cfg, seed)
        # TODO: load generator / retriever / classifier from cfg here
        # (same generator and retriever for ALL methods: fixed protocol).

    def answer(self, question, lang="en"):
        # TODO: implement. Return Result(prediction, retrieval_calls, strategy).
        raise NotImplementedError("multi_step is not implemented yet")
