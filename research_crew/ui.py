import gradio as gr
import sys
import os

# Add the src directory to the sys.path to allow importing research_crew
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from research_crew.crew import ResearchCrew

def ask_crew(query):
    try:
        inputs = {"query": query}
        result = ResearchCrew().crew().kickoff(inputs=inputs)
        return result.raw
    except Exception as e:
        return f"An error occurred: {str(e)}"

# Create the Gradio interface
iface = gr.Interface(
    fn=ask_crew,
    inputs=gr.Textbox(lines=5, placeholder="Enter your research query here...", label="Query"),
    outputs=gr.Markdown(label="Research Report"),
    title="Research CrewAI Interface",
    description="Ask any question about stocks, and the CrewAI agents will research and formulate an answer.",
    theme="soft",
)

if __name__ == "__main__":
    iface.launch()
