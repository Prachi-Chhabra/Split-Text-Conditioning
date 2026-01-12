from typing import List, Dict


class SegmentOrderer:
    """
    Assigns hierarchical levels to split-text segments
    following DiT-ST (§3.2).
    """

    def order(self, split_text_segments: List[Dict]) -> List[Dict]:
        level_map = {"object": 0, "attribute": 1, "relation": 2}
        ordered_segments = []

        for segment in split_text_segments:
            level = level_map.get(segment["type"])
            if level is None:
                # Handle unknown types if necessary, e.g., assign a default level or raise an error
                print(f"Warning: Unknown segment type '{segment['type']}' found.")
                continue

            ordered_segments.append(
                {
                    "text": segment["text"],
                    "level": level,
                }
            )

        # Sort by semantic level (coarse → fine)
        ordered_segments.sort(key=lambda x: x["level"])

        return ordered_segments
