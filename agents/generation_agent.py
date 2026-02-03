class GenerationAgent:
    def __init__(self, client, model_id):
        self.client = client
        self.model_id = model_id

    def generate(self, query, context):
        prompt = f"Answer using only the context below.\nContext:\n{context}\nQuestion:\n{query}"
        response = self.client.models.generate_content(model=self.model_id, contents=prompt)
        return response.text
