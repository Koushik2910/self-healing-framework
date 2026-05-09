from playwright.sync_api import Page, TimeoutError as PlaywrightTimeout
from framework.ai_suggester import get_healed_selector, should_auto_heal
from framework.logger import log_healing

def get_dom_snippet(page: Page, chars: int = 5000) -> str:
    try:
        dom = page.content()
        # Get from the START — nav/header is always at the top
        return dom[:chars]
    except:
        return ""

def heal_and_click(page: Page, selector: str, test_name: str,
                   site: str, context: str = "") -> bool:
    try:
        page.click(selector, timeout=5000)
        return True
    except PlaywrightTimeout:
        print(f"\n[WARNING] Selector failed: {selector}")
        print(f"[INFO] Attempting AI healing...")

        dom_snippet = get_dom_snippet(page)
        result = get_healed_selector(selector, dom_snippet, context)

        new_selector = result.get("new_selector")
        confidence = result.get("confidence", 0)
        reason = result.get("reason", "")

        print(f"[AI] Suggests: {new_selector} (confidence: {confidence}/10)")
        print(f"[REASON] {reason}")

        if should_auto_heal(confidence) and new_selector:
            try:
                page.click(new_selector, timeout=5000)
                log_healing(test_name, site, selector, new_selector,
                            confidence, "auto_healed", "passed")
                print(f"[SUCCESS] Healed successfully!")
                return True
            except Exception as e:
                log_healing(test_name, site, selector, new_selector,
                            confidence, "heal_attempted", "failed")
                return False
        else:
            log_healing(test_name, site, selector, new_selector or "none",
                        confidence, "low_confidence", "needs_review")
            print(f"[REVIEW] Confidence too low ({confidence}/10) — logged for review")
            return False

def heal_and_fill(page: Page, selector: str, value: str,
                  test_name: str, site: str, context: str = "") -> bool:
    try:
        page.fill(selector, value, timeout=5000)
        return True
    except PlaywrightTimeout:
        print(f"\n[WARNING] Fill selector failed: {selector}")
        print(f"[INFO] Attempting AI healing...")

        dom_snippet = get_dom_snippet(page)
        result = get_healed_selector(selector, dom_snippet, context)

        new_selector = result.get("new_selector")
        confidence = result.get("confidence", 0)
        reason = result.get("reason", "")

        print(f"[AI] Suggests: {new_selector} (confidence: {confidence}/10)")
        print(f"[REASON] {reason}")

        if should_auto_heal(confidence) and new_selector:
            try:
                page.fill(new_selector, value, timeout=5000)
                log_healing(test_name, site, selector, new_selector,
                            confidence, "auto_healed", "passed")
                print(f"[SUCCESS] Healed successfully!")
                return True
            except Exception as e:
                log_healing(test_name, site, selector, new_selector,
                            confidence, "heal_attempted", "failed")
                return False
        else:
            log_healing(test_name, site, selector, new_selector or "none",
                        confidence, "low_confidence", "needs_review")
            print(f"[REVIEW] Confidence too low ({confidence}/10) — logged for review")
            return False