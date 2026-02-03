import json
from google.genai import types

class JudgeAgent:
    def __init__(self, client, model_id):
        self.client = client
        self.model_id = model_id

    def evaluate(self, query, answer, context):
        prompt = f"""
        You are an expert evaluator. Return ONLY valid JSON with exactly these keys:
        - context_precision (a number 0-1)
        - faithfulness (a number 0-1)
        - relevance (a number 0-1)
        - comments (a string)

        Context: {context}
        Question: {query}
        Answer: {answer}
        """

        # Initialize response as None so the 'except' block doesn't crash
        response = None 
        
        try:
            # Using config to force JSON output
            response = self.client.models.generate_content(
                model=self.model_id, 
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            
            # Successful parse
            return json.loads(response.text)

        except Exception as e:
            # If we hit a 429 (Quota) or any other error
            error_message = str(e)
            
            # Check if it's a quota error to give a better hint in the UI
            if "429" in error_message:
                comments = "QUOTA EXCEEDED: You've reached the Gemini Free Tier limit. Wait 60s or switch to gemini-1.5-flash-lite."
            else:
                comments = f"Evaluation failed: {error_message}"

            return {
                "context_precision": 0,
                "faithfulness": 0,
                "relevance": 0,
                "comments": comments,
                "error": True
            }