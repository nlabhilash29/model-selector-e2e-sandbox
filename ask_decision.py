"""Ask a decision model a yes/no or pick-one question through OpenRouter.

Decision models answer through a different kind of request than chat models. They return
the answer itself, not a message. Needs OPENROUTER_API_KEY in the environment.

Added by model-selector. It uses only Python's standard library.
"""

import json
import os
import ssl
import time
import urllib.error
import urllib.request

URL = "https://openrouter.ai/api/v1/decisions"


def ask_decision(model, question, state, options=None, answers=("Yes", "No"), timeout=60):
    """Return the answer as text, or raise RuntimeError when there is no clear answer.

    question: your fixed rules and what to decide. state: the case to decide on.
    options: the allowed answers of a pick-one question. Leave it out for a yes/no question.
    answers: the words to return for yes and for no.
    """
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is not set. Set it where this code runs.")
    reply = _send(build_request(model, question, state, options), key, timeout)
    return read_answer(reply, options, answers)


def build_request(model, question, state, options=None):
    decision = {"type": "choice" if options else "noul", "instructions": question}
    if options:
        decision["criteria"] = {option: option for option in options}
    return {"model": model, "state": str(state), "questions": {"decision": decision}}


def read_answer(reply, options=None, answers=("Yes", "No")):
    """The answer in the reply. Anything unexpected is an error, never a guess."""
    found = reply.get("answers") if isinstance(reply, dict) else None
    decision = found.get("decision") if isinstance(found, dict) else None
    if not isinstance(decision, dict):
        raise RuntimeError("The decision model sent a reply without an answer.")
    if decision.get("type") == "refusal":
        raise RuntimeError("The decision model declined to answer.")
    if options:
        if decision.get("choice") in options:
            return decision["choice"]
        raise RuntimeError("The decision model did not pick one of the options.")
    yes = decision.get("noul")  # How likely "yes" is, from 0 to 1.
    if isinstance(yes, bool) or not isinstance(yes, (int, float)) or not 0 <= yes <= 1:
        raise RuntimeError("The decision model did not answer yes or no.")
    return answers[0] if yes >= 0.5 else answers[1]


def _send(body, key, timeout):
    request = urllib.request.Request(URL, data=json.dumps(body).encode("utf-8"), method="POST")
    request.add_header("Content-Type", "application/json")
    request.add_unredirected_header("Authorization", "Bearer " + key)
    opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=_certificates()))
    for attempt in range(3):
        try:
            with opener.open(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            problem = "OpenRouter refused the request (HTTP %s)." % error.code
            if error.code != 429 and error.code < 500:
                raise RuntimeError(problem) from error
        except ValueError as error:
            raise RuntimeError("OpenRouter sent a reply that could not be read.") from error
        except OSError as error:
            problem = "OpenRouter could not be reached: %s" % error
        if attempt < 2:
            time.sleep(attempt + 1)
    raise RuntimeError(problem)


def _certificates():
    context = ssl.create_default_context()
    try:
        import certifi  # Some Python installs, such as on a Mac, come without certificates.

        context.load_verify_locations(certifi.where())
    except (ImportError, OSError):
        pass
    return context
