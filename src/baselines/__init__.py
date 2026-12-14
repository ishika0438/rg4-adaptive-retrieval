from .adaptive_rag import AdaptiveRagStrategy
from .dummy import DummyStrategy
from .multi_step import MultiStepStrategy
from .no_retrieval import NoRetrievalStrategy
from .single_step import SingleStepStrategy

REGISTRY = {
    "dummy": DummyStrategy,
    "no_retrieval": NoRetrievalStrategy,
    "single_step": SingleStepStrategy,
    "multi_step": MultiStepStrategy,
    "adaptive_rag": AdaptiveRagStrategy,
}
