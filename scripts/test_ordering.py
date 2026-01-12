from caption_parsing.caption_parser import CaptionParser
from split_text.split_text_builder import SplitTextBuilder
from ordering.segment_orderer import SegmentOrderer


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

    for seg in ordered:
        print(f"[L{seg['level']}] {seg['text']}")
