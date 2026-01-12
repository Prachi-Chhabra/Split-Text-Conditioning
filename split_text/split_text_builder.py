from typing import List, Dict
from semantic_graph.caption_graph import CaptionGraph


class SplitTextBuilder:
    """
    Converts a CaptionGraph into split-text sentences
    following DiT-ST methodology (§3.2).
    """

    def build(self, graph: CaptionGraph) -> List[Dict]:
        split_segments = []

        # 1. Object-only anchors
        for obj_name in graph.objects:
            split_segments.append({"type": "object", "text": f"a {obj_name}"})

        # 2. Attribute descriptions
        for obj_name, obj_node in graph.objects.items():
            if obj_node.attributes:
                attrs = ", ".join(obj_node.attributes)
                split_segments.append(
                    {
                        "type": "attribute",
                        "text": f"the {obj_name} is {attrs}",
                    }
                )

        # 3. Relation descriptions
        for rel in graph.relations:
            split_segments.append(
                {
                    "type": "relation",
                    "text": f"the {rel.subject} is {rel.relation.replace('_', ' ')} {rel.object}",
                }
            )

        return split_segments
