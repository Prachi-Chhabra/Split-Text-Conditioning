from caption_parsing.caption_parser import CaptionParser
from split_text.split_text_builder import SplitTextBuilder
from ordering.segment_orderer import SegmentOrderer
from injection.schedule_builder import ScheduleBuilder


if __name__ == "__main__":
    caption = (
        "A cute beige and white cat with curious eyes is sitting "
        "on a rug next to a new Nintendo Switch and its original packaging."
    )

    parser = CaptionParser()
    graph = parser.parse(caption)

    builder = SplitTextBuilder()
    split_text = builder.build(graph)

    orderer = SegmentOrderer()
    ordered = orderer.order(split_text)

    scheduler = ScheduleBuilder(num_steps=1000)
    schedule = scheduler.build(ordered)

    for s in schedule:
        print(
            f"[L{s['level']}] "
            f"{s['start_step']:4d} → {s['end_step']:4d} | "
            f"{s['text']}"
        )
