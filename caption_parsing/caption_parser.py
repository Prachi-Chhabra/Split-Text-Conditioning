import json

from caption_parsing.prompts import CAPTION_PARSING_PROMPT
from caption_parsing.llm_interface import call_llm
from semantic_graph.caption_graph import (
    CaptionGraph,
    ObjectNode,
    RelationEdge,
)


class CaptionParser:
    """
    Parses a caption into a semantic graph G = (V, E)
    """

    def parse(self, caption: str) -> CaptionGraph:
        # Avoid Python str.format interpreting JSON braces in the prompt.
        # We only need to substitute the caption; keep all other braces literal.
        prompt = CAPTION_PARSING_PROMPT.replace("{caption}", caption)

        raw_response = call_llm(prompt)

        try:
            parsed = json.loads(raw_response)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"LLM did not return valid JSON.\nResponse:\n{raw_response}"
            ) from e

        objects = {
            name: ObjectNode(name=name, attributes=attrs)
            for name, attrs in parsed.get("objects", {}).items()
        }

        relations = [
            RelationEdge(
                subject=r["subject"],
                relation=r["relation"],
                object=r["object"],
            )
            for r in parsed.get("relations", [])
        ]

        return CaptionGraph(objects=objects, relations=relations)
