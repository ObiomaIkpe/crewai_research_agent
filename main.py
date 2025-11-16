from fastapi import FastAPI
from pydantic import BaseModel
from crew import content_crew
from dotenv import load_dotenv
import os
import traceback  # Add this import

load_dotenv()

app = FastAPI(title="AI Content Crew Service API", version="1.0.0")

class CrewInput(BaseModel):
    topic: str

# define the API endpoint to use the crew
@app.post("/run_content_crew", summary="Run the Content Creation Crew")
async def run_crew_endpoint(input_data: CrewInput):
    # Ensure keys are available before running
    if not os.getenv("GEMINI_API_KEY") or not os.getenv("SERPER_API_KEY"):
        return {"status": "error", "message": "API keys (GEMINI_API_KEY and SERPER_API_KEY) are not set in environment."}

    try:
        # The kickoff method starts the sequential process
        result = content_crew.kickoff(inputs={'topic': input_data.topic})
        
        # The result is the final output of the last task (write_task)
        return {
            "status": "success", 
            "topic_requested": input_data.topic,
            "article_text": str(result),  # Convert to string
            "saved_to_file": "output_article.md"
        }
        
    except Exception as e:
        # Catch and report any runtime errors clearly
        error_msg = f"Crew execution failed: {str(e)}"
        traceback.print_exc()  # Print to console
        return {"status": "error", "message": error_msg}

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "OK", "service": "Content Crew API"}