#I have installed fastapi now I have to import it
##then load a small text generation model from hugging face
##create an end point to accept text 
##return generated text
from fastapi import FastAPI
from pydantic import BaseModel #pydantic is an input gapte keeper of the api ensures structure and type
from transformers import AutoTokenizer, AutoModelForCausalLM , pipeline
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response
import time
import torch
##creating the fastapi app
app = FastAPI()
pipe = None
##metrics shold be global created only once
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint"]
)

REQUEST_LATENCY = Histogram(
    "http_request_latency_seconds",
    "Latency of HTTP requests",
    ["endpoint"]
)
##middleware is used by fastapi to cover all end points , no duplication allowed
@app.middleware("http")
async def prometheus_middleware(request, call_next):
    if request.url.path == "/metrics":
        return await call_next(request)

    start_time = time.time()
    response = await call_next(request)
    latency = time.time() - start_time

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url.path
    ).inc()

    REQUEST_LATENCY.labels(
        endpoint=request.url.path
    ).observe(latency)

    return response


##defining the input schema using Pydantic
class GenerateRequest(BaseModel):
    prompt : str
##loading the model 
@app.on_event("startup")
def load_model():
    global pipe
    model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    ##loading the models tokenizer
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    ##saving the model in cpu
    model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
    device_map="auto")
    pipe = pipeline("text-generation", model=model, tokenizer=tokenizer)
    print("✅ Model loaded successfully and ready to serve requests")

    

##text generation post endpoint
@app.post("/generate")
def text_gen(request : GenerateRequest):
    response = pipe(request.prompt, max_new_tokens=256, do_sample=True)[0]["generated_text"]
    return {"response": response}

##exposing the metrics from which promethus scrapes
@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


