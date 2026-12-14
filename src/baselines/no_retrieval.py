from .base import Result, Strategy


class NoRetrievalStrategy(Strategy):
    name = "no_retrieval"

    def __init__(self, cfg, seed):
        super().__init__(cfg, seed)
        # TODO: load generator / retriever / classifier from cfg here
        # (same generator and retriever for ALL methods: fixed protocol).

    def answer(self, question, lang="en"):
        # TODO: implement. Return Result(prediction, retrieval_calls, strategy).
        raise NotImplementedError("no_retrieval is not implemented yet")
