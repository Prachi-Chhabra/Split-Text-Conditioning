def call_llm(prompt: str) -> str:
    """
    MOCK LLM INTERFACE

    This replaces any real LLM call.
    It returns a fixed semantic parse so that
    the rest of the pipeline can be tested.
    """

    return """
    {
      "objects": {
        "cat": ["cute", "beige", "white"],
        "eyes": ["curious"],
        "rug": [],
        "nintendo switch": ["new"],
        "packaging": ["original"]
      },
      "relations": [
        {
          "subject": "cat",
          "relation": "sitting_on",
          "object": "rug"
        },
        {
          "subject": "cat",
          "relation": "next_to",
          "object": "nintendo switch"
        }
      ]
    }
    """
