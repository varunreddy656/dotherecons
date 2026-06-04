# Gunicorn configuration to prevent timeouts and optimize memory
import multiprocessing

# Increase timeout to 120 seconds to allow for large Excel processing
timeout = 120

# Use multiple workers and threads to utilize 16GB RAM on Hugging Face
workers = 4
threads = 4

# Max requests before worker restart (helps with memory leaks)
max_requests = 50
max_requests_jitter = 5

# Bound address for Hugging Face Spaces
bind = "0.0.0.0:7860"

# Preload app for memory efficiency
preload_app = True
