from openai import OpenAI, OpenAIError


AI_PROVIDER = "groq"
AI_SETTINGS = {
    "groq": {"base_url":"https://api.groq.com/openai/v1", "model":"openai/gpt-oss-120b"}
}

SYSTEM_PROMPT = (
    "You are a careful data assistant inside a small app.You are given a summary"
    "of the app's dataset.Answer using only that summary.If the summary does not"
    "contain the answer,say so instead of guessing.Keep answers short,precise and"
    "understandable for the user"
)

class AI_model:
    def build_data_summary(self,df,sample_rows=5):
        """Turn a Dataframe into a short piece of text the AI can read.
        
        we send a Summary,not the whole table: it is cheaper and faster,
        and it keeps the rest of your data private.
        """
        lines = [f"The dataset has {len(df)} rows and these columns: {",".join(df.columns)}."]

        numbers = df.select_dtypes("number").drop(columns=["row_id"],errors="ignore")
        if not numbers.empty:
            lines.append("Numeric columns (count,mean,min,max):")
            lines.append(numbers.describe().loc[["count","mean","min","max"]].round(2).to_string())

        for column in df.select_dtypes(exclude="number").columns:
            if 1 < df[column].nunique() <=20:
                counts = df[column].value_counts().head(10)
                lines.append(f"Rows per {column}: " + ", ".join(f"{k}: {v}" for k, v in counts.items()))
        
        lines.append(f"First {sample_rows} rows:")
        lines.append(df.head(sample_rows).to_string(index=False))
        return "\n".join(lines)


    def make_client(self,api_key):
        """Create the AI client for the provider chosen above"""
        settings = AI_SETTINGS[AI_PROVIDER]
        return OpenAI(api_key=api_key,base_url=settings["base_url"])

    def ask_ai(self,question,df,api_key=None,history=None,client=None):
        """Ask one question about the data.Returns the answer as text.
        
        history:the earlier chat,a list of {"role":...,"content":...}dictionaries.
        client: can be passed in for testing, so no real network call is made.
        """
        if client is None:
            if not api_key:
                return "No API key found.See the Ask AI page for how to add one."
            client = self.make_client(api_key)

        messages = [
            {"role":"system", "content":SYSTEM_PROMPT},
            {"role":"system", "content":self.build_data_summary(df)},
        ]
        messages += history or []
        messages.append({"role":"user","content":question})

        try:
            response = client.chat.completions.create(
                model=AI_SETTINGS[AI_PROVIDER]["model"],
                messages=messages,
                temperature=0.2,
            )
        except OpenAIError as error:
            return f"The AI service returned an error: {error}"
        return response.choices[0].message.content

