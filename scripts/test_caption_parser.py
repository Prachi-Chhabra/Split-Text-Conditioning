from caption_parsing.caption_parser import CaptionParser


if __name__ == "__main__":
    caption = (
        "A cute beige and white cat with curious eyes is sitting "
        "on a rug next to a new Nintendo Switch and its original packaging."
    )

    parser = CaptionParser()
    graph = parser.parse(caption)

    print(graph.to_dict())
