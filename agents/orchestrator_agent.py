"""
Autonomous Orchestrator Agent (Gemini Function Calling)
"""
import os
import google.generativeai as genai
from google.generativeai.types import content_types
from dotenv import load_dotenv

from agents.tool_registry import AVAILABLE_TOOLS
from voice.text_to_speech import speak
from utils.logger import logger

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

tool_map = {tool.__name__: tool for tool in AVAILABLE_TOOLS}

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(
        model_name='gemini-2.5-flash',
        tools=AVAILABLE_TOOLS,
        system_instruction="You are JDVC, a highly capable autonomous AI voice assistant. When given a complex task, use your tools to complete it. You HAVE tools to take screenshots, view the webcam, read websites, and check system diagnostics. If the user asks what they are holding or what is in the room, USE the webcam tool. For intermediate steps, do not ask the user for permission, just use the tools. Speak naturally. Keep final spoken answers concise."
    )
    chat_session = model.start_chat(enable_automatic_function_calling=False) 
else:
    logger.warning("GEMINI_API_KEY missing from .env file.")
    chat_session = None

def parse_and_execute(command: str) -> str:
    if not command:
        return "I didn't catch that."
        
    if "exit" in command or "shut down" in command or "stop" in command:
        return "exit_command"
        
    if not chat_session:
        return "My AI brain is offline. Please check your API key."

    logger.info(f"Sending command to Gemini: '{command}'")
    
    try:
        response = chat_session.send_message(command)
        
        # Helper to safely extract function calls across different SDK versions
        def extract_function_calls(resp):
            calls = []
            if hasattr(resp, 'candidates') and resp.candidates:
                content = resp.candidates[0].content
                if hasattr(content, 'parts'):
                    for part in content.parts:
                        if hasattr(part, 'function_call') and part.function_call:
                            # The object itself evaluates to true, append it
                            # In some older SDKs, it might just be an object with name/args
                            calls.append(part.function_call)
            return calls

        function_calls = extract_function_calls(response)
        
        # Agentic Loop: Keep executing tools as long as the model requests them
        while function_calls:
            for function_call in function_calls:
                func_name = getattr(function_call, 'name', '')
                args = getattr(function_call, 'args', {})
                
                logger.info(f"Agent Tool Call: {func_name}({args})")
                
                readable_name = func_name.replace("_", " ")
                speak(f"Executing step: {readable_name}.")
                
                if func_name in tool_map:
                    try:
                        # args might be a MapComposite, convert it to dict safely
                        if hasattr(args, 'items'):
                            tool_args = {key: val for key, val in args.items()}
                        else:
                            tool_args = dict(args)
                        result_str = tool_map[func_name](**tool_args)
                    except Exception as e:
                        result_str = f"Error executing {func_name}: {e}"
                        logger.error(result_str)
                else:
                    result_str = f"Error: Tool {func_name} not found."
                    logger.error(result_str)
                
                logger.info(f"Agent Tool Result: {result_str}")
                
                # Format the response back to Gemini so it knows the tool succeeded/failed
                # Using a raw dictionary bypasses any SDK missing-attribute issues
                part = {
                    "function_response": {
                        "name": func_name,
                        "response": {"result": str(result_str)}
                    }
                }
                
                response = chat_session.send_message(part)
            
            # Re-check if the next response also contains function calls
            function_calls = extract_function_calls(response)
                
        # Once the loop finishes, we have our final text answer
        final_text = ""
        if hasattr(response, 'text'):
            final_text = response.text.replace("*", "").replace("#", "").strip()
        elif hasattr(response, 'candidates') and response.candidates:
             parts = response.candidates[0].content.parts
             final_text = " ".join([p.text for p in parts if hasattr(p, 'text')]).replace("*", "").replace("#", "").strip()
             
        return final_text

    except Exception as e:
        logger.error(f"Orchestrator Error: {e}")
        return "I encountered an error while processing your request."
