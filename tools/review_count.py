"""Finds the clinic's Google review count in the built pages, in all seven site languages.
Shared by the last updates/ script (sets the count) and qa_check.py (checks every page agrees).
"about 100 reviews" (topic counts) and the "4.8 from 300 reviews" example are not the clinic's count."""
import re

COUNT = re.compile(
    r"(?<![\d.,])(?<!about )(?<!حوالي )(?<!4\.8 from )(?<!4\.8 من )[1-9]\d{2}"
    r"(?=(?:</strong>)?\s?(?:Google[- ])?(?:patient )?"
    r"(?:reviews|patients|تقييم|مريض|reseñas|отзыв|Rezension|समीक्षा|条谷歌评价))", re.I)
