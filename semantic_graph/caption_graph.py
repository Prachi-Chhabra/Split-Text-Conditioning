from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class ObjectNode:
    """
    Represents a physical or semantic object in the caption.
    Example: cat, rug, Nintendo Switch
    """
    name: str
    attributes: List[str] = field(default_factory=list)


@dataclass
class RelationEdge:
    """
    Represents a relationship between two objects.
    Example: cat --sitting_on--> rug
    """
    subject: str
    relation: str
    object: str


@dataclass
class CaptionGraph:
    """
    Graph G = (V, E) as defined in DiT-ST
    """
    objects: Dict[str, ObjectNode]
    relations: List[RelationEdge]

    def to_dict(self):
        return {
            "objects": {
                name: node.attributes
                for name, node in self.objects.items()
            },
            "relations": [
                {
                    "subject": r.subject,
                    "relation": r.relation,
                    "object": r.object
                }
                for r in self.relations
            ]
        }
