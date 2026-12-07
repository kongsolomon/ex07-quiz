import os                                                      
from dotenv import load_dotenv                                 
from langchain_aws import ChatBedrockConverse                   

load_dotenv()                                                  

def get_llm(max_tokens: int = 512, temperature: float = 0.3):   
    return ChatBedrockConverse(                                
        model=os.getenv("BEDROCK_MODEL_ID"),
        region_name=os.getenv("AWS_DEFAULT_REGION"),          
        max_tokens=max_tokens,                                  
        temperature=temperature,                               
    )