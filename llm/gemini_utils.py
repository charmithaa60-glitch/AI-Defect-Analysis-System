
import time


def generate_content_with_retry(
    model,
    prompt,
    retries=4,
    initial_delay=20
):
    delay = initial_delay

    print(f"[Gemini] Prompt size: {len(prompt)} characters")

    for attempt in range(retries):
        start = time.perf_counter()

        try:
            response = model.generate_content(prompt)

            elapsed = time.perf_counter() - start

            print(
                f"[Gemini] API response: {elapsed:.2f}s | "
                f"Attempt: {attempt + 1}/{retries}"
            )

            return response

        except Exception as e:
            elapsed = time.perf_counter() - start
            err_msg = str(e).lower()

            print(
                f"[Gemini] Request failed after {elapsed:.2f}s: {e}"
            )

            if (
                "429" in err_msg
                or "quota" in err_msg
                or "resourceexhausted" in err_msg
                or "rate limit" in err_msg
            ) and attempt < retries - 1:

                sleep_time = delay

                if "retry in " in err_msg:
                    try:
                        part = err_msg.split("retry in ")[1].split("s")[0]
                        extracted = float(part)
                        if extracted > 0:
                            sleep_time = max(
                                sleep_time,
                                int(extracted) + 3
                            )
                    except Exception:
                        pass

                print(f"[Gemini] Quota retry in {sleep_time}s")
                time.sleep(sleep_time)
                delay *= 2

            else:
                raise

    raise RuntimeError("Gemini request failed after all retries.")
