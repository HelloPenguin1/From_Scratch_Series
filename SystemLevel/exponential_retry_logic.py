import time
import requests
import random

class RateLimitError(Exception):
    '''Raised when an API or service limit is hit'''
    pass
    
def parse_and_validate(data):
    '''Demo function that Parses and validates responses from LLM outputs'''
    return f"Parsed the {data}"


def call_llm_api(prompt):
    '''Demo function that calls LLM API given a user prompt'''
    return f"Response to message: {prompt}"


#Source: https://apxml.com/courses/prompt-engineering-llm-application-development/chapter-7-output-parsing-validation-reliability/implementing-retry-mechanisms


def llm_call_with_exp_retry(prompt, base_delay, max_retries, max_delay):
    '''
    Logic = the delay increases exponentially after each failed attempt. Gives external services
    more time to recover if facing sustained load or issues.
    
    EQ = basedelay * (2** attempt) + jitter 
    
    Also, adding random jitter avoids the scenario where in a widespraid failure, mutliple clients might retry
    simulatenously, causing the load issue all over again. Provides tiny time pockets for API to work for each 
    client
    '''
    last_exception = None
    
    for attempt in range(max_retries):
        try:
            response = call_llm_api(prompt)
            parsed = parse_and_validate(response)
            if not parsed:
                raise ValueError('Response not able to be validated')
            return parsed
            
        except (requests.exceptions.RequestException, ValueError, RateLimitError) as e:   # exception raised, handle with retry logic
            print(f'Raised {attempt+1} failed: {e}')
            last_exception = e
            if attempt < max_retries - 1:
                #if we got attempts left 
                jitter = random.uniform(0,1)
                backoff_time = base_delay * (2 ** attempt)
                backoff_time = min(backoff_time, max_delay)  #ensure it does not go over max_delay parameter
                print(f"Retrying in {backoff_time} seconds ....")
                time.sleep(backoff_time)
            else:
                print('Max retries reached. Failing..')
                raise last_exception  #reraise after final attempt
                
                
            x
            
            
            
        
        
        

        
    
            
    
    

