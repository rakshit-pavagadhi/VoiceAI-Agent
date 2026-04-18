import time

def retry_task(func, max_retries=3):
    for i in range(max_retries):
        try:
            return func()
        except Exception as e:
            if i < max_retries - 1:
                print(f"Attempt {i+1} failed. Retrying...")
                time.sleep(1)
            else:
                print(f"All attempts failed. Error: {e}")
                raise