#lets Python build file paths
from pathlib import Path

#lets us add a folder to the list Python searches for imports
import sys

#finds the folder that holds Jacob's engine_simulator.py
SIMULATOR_DIR = Path(__file__).resolve().parent.parent / "Tune-Semester-Project-main"

#adds that folder so Python can find engine_simulator.py
sys.path.append(str(SIMULATOR_DIR))

#imports the new engine simulation and the functions that load boost and fuel maps
from engine_simulator import EngineConfig, EngineSimulator, plot_result, get_boost_map, get_fuel_map

#allows us to store graph in memory
from io import BytesIO

#passes the user's engine settings to engine_simulator.py
def configure_simulation(settings):

    #stores the user's inputs in the new EngineConfig class
    config = EngineConfig(
        elevation_m=settings.elevation,
        na_peak_hp=settings.horsepower,
        max_boost_psi=settings.boostPSI,
        redline_rpm=settings.redLineRPM,
        idle_rpm=settings.idleRPM
    )

    #returns the configuration for the simulation
    return config


#runs the simulation using the user's settings and chosen boost map
def run_simulation(config, boost_map_name, fuel_type):

    #uses the simulator's built-in boost curve unless the user picked a map
    boost_map = None

    #loads the boost map file if the user picked one
    if boost_map_name != "default":
        boost_map = get_boost_map(boost_map_name)

    #loads the fuel map for the fuel type the user picked (91, 93 or E85)
    fuel_map = get_fuel_map(fuel_type)

    #creates the simulator using the user's engine settings, boost map and fuel map
    simulator = EngineSimulator(config, boost_map=boost_map, fuel_map=fuel_map)

    #runs 45 seconds of simulated engine data
    result = simulator.run(duration_s=45)

    #stores the graph in memory
    image_buffer = BytesIO()

    #creates the MAP, RPM, HP/torque and throttle graphs using the simulation results
    plot_result(result, config, image_buffer)

    #moves back to the beginning of the image data
    image_buffer.seek(0)

    #returns the graph to FastAPI
    return image_buffer.getvalue()
