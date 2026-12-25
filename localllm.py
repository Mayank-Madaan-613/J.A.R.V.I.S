import openvino_genai as genai
from openvino import Core
import time
import re

core=Core()
class localLLM:
    def __init__(self,device:str):
        self.device=device
        self.model="C:/OpenVINO-LLM/llama3.2-1b-q8_0.gguf"
        st=time.perf_counter()
        self.pipe=genai.LLMPipeline(self.model,self.device)
        self.config=genai.GenerationConfig()
        self.config.max_new_tokens=100
        print("model loaded in: ",st-time.perf_counter())
    def prompt(self,query):
        st=time.perf_counter()
        res=self.pipe.generate(query+"(keep it short)",self.config,stream=True)
        print(res,end="",flush=True)
        print("\n Response in: ",st-time.perf_counter())
        res=re.sub("\*","",res)
        return res

prompt="Explain vision transformers in simple words"
model="C:/OpenVINO-LLM/llama3.2-1b-q8_0.gguf"
def infer_device(device):
    print("="*35)
    print("Test Device: ",device)
    print("="*35)
    try:
        st_load=time.perf_counter()
        pipe=genai.LLMPipeline(model,device)
        load_time=time.perf_counter()-st_load
        config=genai.GenerationConfig()
        config.max_new_tokens=100
        start=time.perf_counter()
        res=pipe.generate(prompt,config)
        elapsed=time.perf_counter()-start
        print("Response:\n",res)
        print(f"Loading Time: {round(load_time,2)}")
        print(f"inference Time: {round(elapsed,2)}")
    except Exception as e:
        print(f"Error Occured while loading and inferencing: {str(e)}")
test_device="GPU"
if __name__=="__main__":
    obj=localLLM(test_device)
    obj.prompt("how are you?")




