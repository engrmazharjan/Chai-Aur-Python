import time

wait_time = 1
max_retries = 5
attempts = 0

while attempts < max_retries:
    print(f"Attempt {attempts + 1} of {max_retries} waiting {wait_time} seconds")
    time.sleep(wait_time)
    wait_time *= 2
    attempts += 1

print("You have been locked out of your account")