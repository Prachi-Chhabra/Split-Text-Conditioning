from caption_parsing.caption_parser import CaptionParser
from split_text.split_text_builder import SplitTextBuilder


if __name__ == "__main__":
    caption = (
        "A cute beige and white cat with curious eyes is sitting "
        "on a rug next to a new Nintendo Switch and its original packaging."
    )

    parser = CaptionParser()
    graph = parser.parse(caption)

    builder = SplitTextBuilder()
    split_text = builder.build(graph)

    for i, s in enumerate(split_text):
        print(f"{i+1}. {s}")
