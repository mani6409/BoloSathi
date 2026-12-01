from typing import List, Tuple
from ..database.models import Scheme

def build_response(
    intent: str,
    schemes: List[Scheme],
    language: str,
    original_message: str,
) -> Tuple[str, bool, List[int] | None, List[str] | None]:
    """Create a simple text reply.
    Returns:
        reply (str): The answer to be spoken.
        needs_clarification (bool): Whether we need more info.
        scheme_ids (list[int] | None): IDs of schemes referenced.
        source_urls (list[str] | None): URLs for the schemes.
    """
    # Helper to pick appropriate description based on language
    def scheme_desc(s: Scheme) -> str:
        if language.startswith("hi") and s.description_hi:
            return s.description_hi
        return s.description_en or s.description or ""

    if not schemes:
        reply = {
            "en": "I couldn't find any relevant government scheme. Please try a different query.",
            "hi": "मुझे कोई संबंधित सरकारी योजना नहीं मिली। कृपया कोई अलग प्रश्न पूछें।",
        }.get(language, "I couldn't find any relevant scheme.")
        return reply, False, None, None

    # For now we handle only the first matched scheme for simplicity
    scheme = schemes[0]
    scheme_id = scheme.id
    url = scheme.source_url

    # Build language‑specific answer snippets
    if intent == "benefits":
        info = scheme.benefits
        label = {
            "en": "Benefits",
            "hi": "लाभ",
        }.get(language, "Benefits")
    elif intent == "eligibility":
        info = scheme.eligibility
        label = {
            "en": "Eligibility",
            "hi": "पात्रता",
        }.get(language, "Eligibility")
    elif intent == "documents":
        info = scheme.documents
        label = {
            "en": "Required documents",
            "hi": "आवश्यक दस्तावेज़",
        }.get(language, "Documents")
    elif intent == "application":
        info = scheme.application
        label = {
            "en": "How to apply",
            "hi": "आवेदन कैसे करें",
        }.get(language, "Application")
    else:  # generic scheme info
        info = scheme_desc(scheme)
        label = None

    if not info:
        # Fallback generic response
        reply = {
            "en": f"Information about {scheme.name} is not available in the requested language.",
            "hi": f"{scheme.name} के बारे में जानकारी उपलब्ध नहीं है।",
        }.get(language, f"Info about {scheme.name} not available.")
        return reply, False, [scheme_id], [url] if url else None

    if label:
        reply = f"{label}: {info}"
    else:
        # Include scheme name for generic responses
        reply = f"{scheme.name}: {info}"

    return reply, False, [scheme_id], [url] if url else None
