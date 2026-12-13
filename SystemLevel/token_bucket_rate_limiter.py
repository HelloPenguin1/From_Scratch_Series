
import time

class TokenBucket:
    def __init__(self, capacity: int = 10, refill_rate: int = 2):
        #how many tokens the bucket currently stores
        self.tokens = capacity  #initiate with full capacity
        #max capacity it can handle
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.last_refill_time = time.monotonic()
        
    def _refill(self):
        #calc elapsed time
        now = time.monotonic()
        elapsed = now - self.last_refill_time
        
        #how many tokens to refil
        tokens_to_refill = elapsed * self.refill_rate
        self.tokens+=tokens_to_refill
        
        #ensure cap is at capacity and does not overfill
        self.tokens = min(self.tokens, self.capacity)
        self.last_refill_time = now
        
    def allow_request(self):
        #refill first as needed
        self._refill()
        if self.tokens >= 1:
            #if a token is available, use it
            self.tokens-=1
            return True
        return False
    
    
    

if __name__ == '__main__':

    bucket = TokenBucket(3, 1)

    print("Token Bucket Rate Limiter")
    print(f"Initial tokens: {bucket.tokens}")
    print("Capacity: 3 | Refill rate: 1 token/second")
    print("Press ENTER to send a request. Type 'q' to quit.\n")

    while True:

        command = input("Press ENTER to send request: ")

        if command.lower() == 'q':
            break

        if bucket.allow_request():
            print("REQUEST ACCEPTED")
        else:
            print("REQUEST REJECTED - Rate limit exceeded")

        print(f"Available tokens: {bucket.tokens:.2f}")
        print("-" * 35)