from typing import List, Dict, Tuple


class ScheduleBuilder:
    """
    Assigns diffusion timestep windows to ordered split-text segments.
    This version uses dynamically calculated injection points.
    """

    def __init__(self, num_steps: int):
        self.num_steps = num_steps

    def build(self, ordered_segments: List[Dict], injection_points: Tuple[int, int, int]) -> List[Dict]:
        """
        Builds the schedule based on adaptive injection points.

        Args:
            ordered_segments: The list of segments sorted by semantic level.
            injection_points: A tuple of (s_obj, s_rel, s_attr).
        """
        s_obj, s_rel, s_attr = injection_points
        
        # The windows are now defined by the dynamic injection points
        level_windows = {
            0: (s_obj, s_rel),      # Object injection window
            1: (s_attr, self.num_steps), # Attribute injection window
            2: (s_rel, s_attr),     # Relation injection window
        }
        
        print("\n--- Building Schedule with Dynamic Windows ---")
        print(f"Object Window: {level_windows[0]}")
        print(f"Relation Window: {level_windows[2]}")
        print(f"Attribute Window: {level_windows[1]}")
        print("------------------------------------------")

        scheduled = []
        for seg in ordered_segments:
            level = seg["level"]
            
            # A key change from the paper: Attributes are injected *after* relations.
            # The paper's text says object-relation-attribute, so we map levels accordingly.
            if level == 1: # Attribute
                start_step, end_step = level_windows[1]
            elif level == 2: # Relation
                start_step, end_step = level_windows[2]
            else: # Object
                start_step, end_step = level_windows[0]

            scheduled.append(
                {
                    "text": seg["text"],
                    "level": level,
                    "start_step": start_step,
                    "end_step": end_step,
                }
            )

        return scheduled
