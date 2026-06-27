import re


class RuleBasedExtractor:

    MAKE_PATTERNS = {
        "freightliner": "Freightliner",
        "frht": "Freightliner",
        "frt": "Freightliner",
        "volvo": "Volvo",
        "volo": "Volvo",
        "kenworth": "Kenworth",
        "kw": "Kenworth",
        "peterbilt": "Peterbilt",
        "pet": "Peterbilt",
        "pb": "Peterbilt",
        "mack": "Mack",
        "international": "International",
        "intl": "International",
        "cascadia": "Cascadia",
        "cas": "Cascadia",
        "western star": "Western Star",
    }

    @staticmethod
    def extract(notes: str) -> dict:
        text = str(notes or "").lower()
        result = {
            "truck_make": "Unknown",
            "truck_age": "Unknown",
            "truck_mileage": "Unknown",
            "truck_hp": "Unknown",
            "budget": "Unknown",
            "finance_cash": "Unknown",
            "trade_in": "Unknown",
            "preferred_contact": "Unknown",
            "lead_status": "Unknown",
            "human_intervention": "Unknown",
            "extra_information": "",
            "next_action": "Unknown",
        }

        result["truck_make"] = RuleBasedExtractor.extract_make(text)
        result["truck_age"] = RuleBasedExtractor.extract_age(text)
        result["truck_mileage"] = RuleBasedExtractor.extract_mileage(text)
        result["truck_hp"] = RuleBasedExtractor.extract_hp(text)
        result["budget"] = RuleBasedExtractor.extract_budget(text)
        result["finance_cash"] = RuleBasedExtractor.extract_finance(text)
        result["trade_in"] = RuleBasedExtractor.extract_trade_in(text)
        result["preferred_contact"] = RuleBasedExtractor.extract_contact(text)
        result["lead_status"] = RuleBasedExtractor.extract_status(text)
        result["human_intervention"] = RuleBasedExtractor.extract_human_intervention(text)
        result["extra_information"] = RuleBasedExtractor.extract_extra_information(text)
        result["next_action"] = RuleBasedExtractor.extract_next_action(text)

        return result

    @staticmethod
    def extract_make(text: str):
        best_match = None

        for pattern, value in RuleBasedExtractor.MAKE_PATTERNS.items():
            match = re.search(rf"\b{re.escape(pattern)}\b", text)

            if match is None:
                continue

            if best_match is None or match.start() < best_match[0]:
                best_match = (match.start(), value)

        if best_match is not None:
            return best_match[1]

        return "Unknown"

    @staticmethod
    def extract_age(text: str):
        range_match = re.search(r"\b(19\d{2}|20\d{2}|\d{2})\s*[-/]\s*(19\d{2}|20\d{2}|\d{2})\b", text)
        if range_match:
            start = range_match.group(1)
            end = range_match.group(2)

            if len(start) == 2:
                start = "20" + start

            if len(end) == 2:
                end = start[:2] + end

            return f"{start}-{end}"

        single_year = re.search(r"\b(19\d{2}|20\d{2})\b", text)
        if single_year:
            return single_year.group(1)

        return "Unknown"

    @staticmethod
    def extract_mileage(text: str):
        between_range_match = re.search(
            r"\bbetween\s+(\d+(?:\.\d+)?)(\s*k)?\s+(?:and|to|-)\s+(\d+(?:\.\d+)?)(\s*k)?\s*(?:kms?|kilometres?|miles?|mi)\b",
            text,
        )
        if between_range_match:
            start = float(between_range_match.group(1))
            end = float(between_range_match.group(3))

            if between_range_match.group(2) and start < 1000:
                start *= 1000
            if between_range_match.group(4) and end < 1000:
                end *= 1000

            return f"{int(start)}-{int(end)}"

        # Keep ranges exactly when kms/miles are explicitly present, e.g. 400k-500k kms
        range_match = re.search(
            r"\b(\d+(?:\.\d+)?)\s*k\s*[-/]\s*(\d+(?:\.\d+)?)\s*k\s*(?:kms?|kilometres?|miles?|mi)\b",
            text,
        )
        if range_match:
            start = int(float(range_match.group(1)) * 1000)
            end = int(float(range_match.group(2)) * 1000)
            return f"{start}-{end}"

        # Handle mixed forms like 400k-500 kms / 400-500k kms
        mixed_k_range_match = re.search(
            r"\b(\d+(?:\.\d+)?)(\s*k)?\s*[-/]\s*(\d+(?:\.\d+)?)(\s*k)?\s*(?:kms?|kilometres?|miles?|mi)\b",
            text,
        )
        if mixed_k_range_match:
            start = float(mixed_k_range_match.group(1))
            end = float(mixed_k_range_match.group(3))

            if mixed_k_range_match.group(2) and start < 1000:
                start *= 1000
            if mixed_k_range_match.group(4) and end < 1000:
                end *= 1000

            return f"{int(start)}-{int(end)}"

        range_plain_match = re.search(
            r"\b(\d{1,3}(?:,\d{3})+|\d+)\s*[-/]\s*(\d{1,3}(?:,\d{3})+|\d+)\s*(?:kms?|kilometres?|miles?|mi)\b",
            text,
        )
        if range_plain_match:
            start = int(range_plain_match.group(1).replace(",", ""))
            end = int(range_plain_match.group(2).replace(",", ""))
            return f"{start}-{end}"

        patterns = [
            r"\b(?:max|around|approx(?:\.|imately)?|near|under|below)\s*(\d+(?:\.\d+)?)\s*k\s*(?:kms?|kilometres?|miles?|mi)\b",
            r"\b(\d+(?:\.\d+)?)\s*k\s*(?:kms?|kilometres?|miles?|mi)\b",
            r"\b(\d+(?:\.\d+)?)\s*(?:kms?|kilometres?|miles?|mi)\b",
            r"\b(\d+(?:\.\d+)?)\s*million\s*(?:kms?|kilometres?|miles?|mi)\b",
            r"\b(\d{1,3}(?:,\d{3})+)\s*(?:kms?|kilometres?|miles?|mi)\b",
        ]

        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                raw_value = match.group(1).replace(",", "")
                if "million" in pattern:
                    return int(float(raw_value) * 1000000)
                if "k" in pattern or "thousand" in pattern:
                    return int(float(raw_value) * 1000)
                return int(float(raw_value.replace(",", "")))

        return "Unknown"

    @staticmethod
    def extract_budget(text: str):
        # Strict rule: budget extraction only when '$' is present in the note.
        if "$" not in text:
            return "Unknown"

        between_match = re.search(
            r"\bbetween\s+\$\s*(\d+(?:\.\d+)?)\s*(k)?\s*(?:and|to|-)\s*\$?\s*(\d+(?:\.\d+)?)\s*(k)?\b",
            text,
        )
        if between_match:
            s = float(between_match.group(1))
            e = float(between_match.group(3))
            has_k = bool(between_match.group(2) or between_match.group(4))
            s_val = int(s * 1000 if has_k and s < 1000 else s)
            e_val = int(e * 1000 if has_k and e < 1000 else e)
            return f"{s_val}-{e_val}"

        more_match = re.search(r"\b(?:more\s+than|above|over)\s*\$\s*(\d+(?:\.\d+)?)\s*k\b", text)
        if more_match:
            return f"More than {int(float(more_match.group(1)) * 1000)}"

        under_word_match = re.search(r"\b(?:under|below|max|maximum)\s*\$\s*(\d+(?:\.\d+)?)\s*k\b", text)
        if under_word_match:
            return f"Under {int(float(under_word_match.group(1)) * 1000)}"

        range_match = re.search(r"\$\s*(\d+(?:\.\d+)?)\s*k\s*[-/]\s*\$?\s*(\d+(?:\.\d+)?)\s*k(?!\s*(?:km|kms|kilomet(?:re|er)?s?|miles?|mi)\b)", text)
        if range_match:
            start_raw = float(range_match.group(1))
            end_raw = float(range_match.group(2))

            start = int(start_raw * 1000 if start_raw < 1000 else start_raw)
            end = int(end_raw * 1000 if end_raw < 1000 else end_raw)

            return f"{start}-{end}"

        # Single $xxk
        single_match = re.search(r"\$\s*(\d+(?:\.\d+)?)\s*k(?!\s*(?:km|kms|kilomet(?:re|er)?s?|miles?|mi)\b)", text)
        if single_match:
            return int(float(single_match.group(1)) * 1000)

        # Dollar range without k, e.g. $50000-$65000
        dollar_range = re.search(
            r"\$\s*(\d{3,})(?:\.\d+)?\s*[-/]\s*\$?\s*(\d{3,})(?:\.\d+)?\b",
            text,
        )
        if dollar_range:
            return f"{int(float(dollar_range.group(1)))}-{int(float(dollar_range.group(2)))}"

        # Single dollar amount, e.g. $60000
        dollar_single = re.search(r"\$\s*(\d{3,})(?:\.\d+)?\b", text)
        if dollar_single:
            return int(float(dollar_single.group(1)))

        return "Unknown"

    @staticmethod
    def extract_hp(text: str):
        hp_match = re.search(r"\b(\d{2,4})\s*(?:h\s*\.?\s*p\.?|horse\s*power)\b", text)
        if hp_match:
            return int(hp_match.group(1))

        # sometimes users write HP marker before number: hp 500, h.p. 500, H P 500
        context_match = re.search(r"\b(?:h\s*\.?\s*p\.?|horse\s*power|power)\s*(\d{2,4})\b", text)
        if context_match:
            return int(context_match.group(1))

        return "Unknown"

    @staticmethod
    def extract_finance(text: str):
        if "finance" in text or "loan" in text:
            return "Finance"
        if "cash" in text:
            return "Cash"
        return "Unknown"

    @staticmethod
    def extract_trade_in(text: str):
        if re.search(r"\btrade[- ]?in\b", text) or re.search(r"\btrade\b", text):
            return "Yes"
        return "Unknown"

    @staticmethod
    def extract_contact(text: str):
        if "whatsapp" in text or re.search(r"\bwtsp\b", text) or re.search(r"\bwa\b", text):
            return "WhatsApp"
        if "email" in text:
            return "Email"
        if "sms" in text or "text" in text:
            return "SMS"
        if re.search(r"\bcall\b", text) or re.search(r"\bphone\b", text) or re.search(r"\bph\b", text):
            return "Phone"
        return "Unknown"

    @staticmethod
    def extract_status(text: str):
        if "hot" in text:
            return "Hot"
        if "warm" in text:
            return "Warm"
        if "cold" in text:
            return "Cold"
        return "Unknown"

    @staticmethod
    def extract_next_action(text: str):
        phrases = {
            "call back": "Call back",
            "call again": "Call back",
            "call customer again": "Call back",
            "call later": "Call back",
            "phone again": "Call back",
            "ph kar": "Call back",
            "ph karna": "Call back",
            "phone kar": "Call back",
            "follow up next week": "Follow up next week",
            "follow up tomorrow": "Follow up tomorrow",
            "did not pick up": "Call back",
            "didn't pick up": "Call back",
            "did not answer": "Call back",
            "no answer": "Call back",
            "not picked up": "Call back",
            "busy": "Call back",
            "aakevekh leo": "Schedule visit",
            "aake vekh leo": "Schedule visit",
            "aake dekh leo": "Schedule visit",
            "dekh reha si": "Follow up later",
            "dekh reha": "Follow up later",
            "mai dekh reha si": "Follow up later",
            "postpone krta": "Follow up later",
            "postpone": "Follow up later",
        }

        for phrase, action in phrases.items():
            if phrase in text:
                return action

        return "Unknown"

    @staticmethod
    def extract_human_intervention(text: str):
        # Heuristic severity: High, Moderate, Low
        high_keywords = [
            "finance", "loan", "documents", "work permit", "verification", "pr", "immigration",
            "title", "insurance", "legal"
        ]

        moderate_keywords = [
            "owner operator", "multiple", "maybe", "consider", "not sure", "think", "soch", "koi",
            "operator"
        ]

        text_l = text.lower()

        for kw in high_keywords:
            if re.search(rf"\b{re.escape(kw)}\b", text_l):
                return "High"

        for kw in moderate_keywords:
            if re.search(rf"\b{re.escape(kw)}\b", text_l):
                return "Moderate"

        # If next action is call back / busy -> Low
        if any(x in text_l for x in ["did not pick up", "didn't pick up", "busy", "call back", "call later"]):
            return "Low"

        return "Low"

    @staticmethod
    def extract_extra_information(text: str):
        extras = []

        # Location
        loc_match = re.search(r"lives in ([A-Za-z ]+)", text)
        if loc_match:
            extras.append(f"Lives in {loc_match.group(1).strip()}")

        # Mention of multiple trucks
        if re.search(r"\b(three|2|3|multiple|many) truck|3 truck|3 trucks|many trucks\b", text):
            extras.append("Multiple trucks mentioned")

        # Busy / callback hints
        if any(x in text for x in ["did not pick up", "busy", "call back", "call later", "no answer"]):
            extras.append("Requires call-back")

        # Language hint (Punjabi/Hindi)
        if re.search(r"\b(mai|mera|soch|dekh|koi|vekh|aake)\b", text):
            extras.append("Non-English/Punjabi phrases present")

        # Finance note
        if any(x in text for x in ["finance", "loan", "cash", "budget"]):
            extras.append("Finance/price mentioned")

        # Short summary of numeric mentions (years/budget/mileage)
        years = re.findall(r"\b(19\d{2}|20\d{2}|\d{2})\b", text)
        if years:
            extras.append(f"Years: {', '.join(list(set(years))[:3])}")

        kms = re.findall(r"(\d+[kK])\b", text)
        if kms:
            extras.append(f"Mileage hints: {', '.join(kms[:3])}")

        return "; ".join(extras)
