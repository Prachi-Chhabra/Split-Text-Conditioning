CAPTION_PARSING_PROMPT = """
You are a vision-language semantic parser.

Given a caption, extract:
1. Objects (physical or semantic entities)
2. Attributes describing each object
3. Relations between objects

Rules:
- Objects must be nouns (e.g., cat, table, packaging)
- Attributes must be descriptive (color, size, state, texture)
- Relations must be spatial or semantic (e.g., sitting_on, next_to, holding)
- Do NOT invent objects or relations
- Use concise lowercase phrases
- Return valid JSON only

Return format:
{
  "objects": {
    "object_name": ["attribute1", "attribute2"]
  },
  "relations": [
    {
      "subject": "object1",
      "relation": "relation_name",
      "object": "object2"
    }
  ]
}

Caption:
"{caption}"
"""
