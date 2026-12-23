from typing import Any

from .context import SpanContext

class Propagator:
    def inject(self, span_context: SpanContext, carrier: Any) -> None: ...  # carrier type depends on the propagator
    def extract(self, carrier: Any) -> SpanContext: ...  # carrier type depends on the propagator
