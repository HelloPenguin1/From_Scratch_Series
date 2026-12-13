import time
import requests

class RateLimitError(Exception):
    '''Raised when an API or service limit is hit'''
    pass
    
def parse_and_validate(data):
    '''Demo function that Parses and validates responses from LLM outputs'''
    return f"Parsed the {data}"


def call_llm_api(prompt):
    '''Demo function that calls LLM API given a user prompt'''
    return f"Response to message: {prompt}"


MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 1

def make_llm_call_with_simple_retry(prompt):
    last_exception = None
    for attempt in range(MAX_RETRIES):
        try:
            response = call_llm_api(prompt)
            parsed = parse_and_validate(response)
            if parsed is None:
                raise ValueError('Output Validation Failed')
            return parsed
        
            
        except (requests.exceptions.RequestException, ValueError, RateLimitError) as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < MAX_RETRIES - 1:
                print(f"Retrying in {RETRY_DELAY_SECONDS} seconds ....")
                time.sleep(RETRY_DELAY_SECONDS)
            else:
                print("Max retries exceeded. Failing...")
                raise last_exception
            
            
            
    
    

