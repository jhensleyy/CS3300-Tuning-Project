#imports CORSMiddleware to allow React to communicate w FastAPI
from fastapi.middleware.cors import CORSMiddleware

#Imports FastAPI to create the backend server
from fastapi import FastAPI

#imports BaseModel and FIeld to store and validate user inputs
from pydantic import BaseModel, Field

#import literal to limit the allowed fuel types
from typing import Literal

#import adapter to connect FastAPI to engine_simulator.py
from backend.simulation_adapter import configure_simulation

#allows FastAPI to return the graph as an image
from fastapi.responses import Response

#imports function tha runs simulation engine
from backend.simulation_adapter import run_simulation


#Creates the backend server
app = FastAPI()

#allows React to send requests to the Python backend
app.add_middleware(
    CORSMiddleware, 

    #addresses allowed to communiccate with the backend
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],

    #alllows React to send POST requests
    allow_methods=["POST"],

    #allows React to send data in JSON format
    allow_headers=["Content-Type"]
)

#stores and checks engine settings
class EngineSettings(BaseModel):
    elevation: float = Field(ge=-400, le=8000)
    idleRPM: int = Field(ge=500, le=1000)
    redLineRPM: int = Field(ge=5000, le=10000)
    horsepower: float = Field(ge=1, le=1000)
    boostPSI: float = Field(le=45)
    fuelType: Literal["91","93","E85"]
    boostMap: str = "default"

#checks if the backend is running
@app.get("/")
def home():
    return {"message": "Backend is running"}

#receives engine settings
@app.post("/simulate")
def simulate(settings: EngineSettings):

    #passes the engine settings to engine_simulator.py through adapter
    configure_simulation(settings)
    
    #sends settings back to host
    return {
        "message": "Engine settings received",
        "settings": settings.model_dump()
        }

#runs engine simulation and returns the MAP, RPM, HP/torque and throttle graphs
@app.post("/simulate-graph")
def simulate_graph(settings: EngineSettings):

    #stores the engine configuration returned by the adapter
    config = configure_simulation(settings)
    
    #runs the simulation using the user's engine settings, chosen boost map and fuel type
    image_data = run_simulation(config, settings.boostMap, settings.fuelType)

    #sends the image back to React
    return Response(content=image_data, media_type="image/png")