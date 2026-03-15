from groq import Groq, BadRequestError
import json
client = Groq()

SYSTEM_PROMPT = """
Return ONLY valid JSON.
No explanation.
No markdown.

Format:
{"tool":"search_on_web|final_answer","content":"string"}
"""


def call_llm(prompt: str, grammar=None):
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        stream=False,
    )

    message = completion.choices[0].message
    raw = message.content
    return raw


class LlmServerRuntime:
    def start_llm_server(self):
        pass

    def generate(self, prompt: str, grammar=None):

        try:
            raw = call_llm(prompt, grammar)
            return raw

        except BadRequestError as e:

            if "json_validate_failed" in str(e):
                print("[Retry] JSON validation failed, retrying...")
                try:
                    return call_llm(prompt, grammar)
                except BadRequestError:
                    pass  # se falhar de novo, cai no fallback abaixo

            # fallback seguro (não quebra o kernel)
            return json.dumps({
                "tool": "final_answer",
                "content": "Internal formatting error."
            })