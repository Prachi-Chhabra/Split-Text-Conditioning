import config  # Loads environment variables from .env
import json
from caption_parsing.caption_parser import CaptionParser
from split_text.split_text_builder import SplitTextBuilder
from ordering.segment_orderer import SegmentOrderer
from injection.schedule_builder import ScheduleBuilder
from injection.dynamic_scheduler import DynamicScheduler

def main():
    """
    Main function to run the full parsing and scheduling pipeline.
    """
    # Example caption from the DiT-ST paper
    caption = (
        "A cute beige and white cat with large, curious eyes is sitting on a rug "
        "next to a new Nintendo Switch and its original packaging, "
        "inquisitively looking up."
    )

    print(f"Parsing caption: '{caption}'\n")

    try:
        # 1. Parse the caption to get the semantic graph
        parser = CaptionParser()
        graph = parser.parse(caption)
        print("--- 1. Parsed Semantic Graph ---")
        print(json.dumps(graph.to_dict(), indent=2))
        
        # 2. Build split-text segments from the graph
        builder = SplitTextBuilder()
        split_segments = builder.build(graph)
        print("\n--- 2. Built Split-Text Segments ---")
        print(json.dumps(split_segments, indent=2))

        # 3. Order the segments hierarchically
        orderer = SegmentOrderer()
        ordered_segments = orderer.order(split_segments)
        print("\n--- 3. Ordered Segments ---")
        print(json.dumps(ordered_segments, indent=2))

        # 4. Calculate adaptive injection timesteps
        print("\n--- 4. Calculating Dynamic Injection Timesteps ---")
        NUM_DIFFUSION_STEPS = 1000
        dynamic_scheduler = DynamicScheduler(num_steps=NUM_DIFFUSION_STEPS)
        injection_points = dynamic_scheduler.get_adaptive_timesteps()
        print(f"  > Determined Injection Points (s_obj, s_rel, s_attr): {injection_points}")

        # 5. Build the final injection schedule
        schedule_builder = ScheduleBuilder(num_steps=NUM_DIFFUSION_STEPS)
        final_schedule = schedule_builder.build(ordered_segments, injection_points)
        
        print("\n--- 5. Final Injection Schedule ---")
        print(json.dumps(final_schedule, indent=4))
        print("---------------------------------")


    except Exception as e:
        print(f"An error occurred: {e}")
        # Also print traceback for more details
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
