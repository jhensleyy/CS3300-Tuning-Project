This project simulates engine performance data, with a focus on accurately calculating horsepower and torque and verifying those results through automated tests.
It is intended to help test and visualize engine characteristics such as MAP (Manifold Absolute Pressure), RPM, horsepower, torque and throttle position over a simulated period.
It builds on the original open-source engine tuning program by Tara Prasad and Sreya Kalyan, and was extended for UCCS CS 3300 by Jared Castillo, Jacob Hensley, Joseph Mullan and Kaden Mundie.

Features:
- Simulates 45 seconds of engine data across idle, cruise, acceleration and deceleration.
- Calculates horsepower from your engine's settings and torque from horsepower and RPM (Torque = HP x 5252 / RPM).
- Boost maps for different turbo behavior: Early Spool, Late Spool, Midrange Taper and Stock.
- Fuel maps for 91 octane, 93 octane and E85.
- A website (React and FastAPI) to enter your settings and view the results in your browser.
- Outputs a graph of MAP, RPM, horsepower and torque, and throttle position over time.
- Includes 123 automated tests using pytest.

What you need:
- Windows 11 (tested). macOS and Linux should work, but start-dev.bat is Windows only.
- Python 3.15.2 (tested) with FastAPI, Uvicorn, Pydantic, Matplotlib and pytest.
- Node.js 26.13.1 (tested) with npm.
- Any modern web browser, such as Chrome.

How to install (one time):
- Install Node.js (LTS) from https://nodejs.org with the default options.
- Open a terminal in the CS3300-Tuning-Project folder and install the Python packages:
    python -m pip install fastapi uvicorn pydantic matplotlib pytest
- Install the website packages:
    cd frontend
    npm install

How to run the website:
- In the CS3300-Tuning-Project folder, double-click start-dev.bat.
    - Two terminal windows open, one for the backend and one for the website. Leave both open.
    - If "py" is not recognized, or you are not on Windows, start them yourself in two terminals:
        python -m uvicorn backend.main:app --reload
        cd frontend
        npm run dev
- Open http://localhost:5173 in your browser.
- Read the disclaimer and click "I Understand and Continue".
- Enter your settings and click "Run Simulation".
- To stop, close the browser tab and both terminal windows.

Regarding User inputs:
- The website asks for the following inputs:
    Elevation (meters)
        - Enter the altitude in meters where the engine operates (e.g., 0 for sea level, 1840 for Colorado Springs).
        - Range accepted: -400 to 8000 meters
    Idle RPM
        - Enter the RPM your engine idles at (e.g., 800).
        - Range accepted: 500 to 1000 RPM
    Redline RPM
        - Enter the maximum RPM your engine reaches (e.g., 7000).
        - Range accepted: 5000 to 10000 RPM
    Naturally aspirated horsepower
        - Enter the peak horsepower your engine produces without boost (e.g., 300).
        - Range accepted: 1 to 1000
    Target boost pressure (PSI)
        - Enter the maximum boost pressure your boost system can produce in PSI, including atmospheric pressure
          (e.g., if atmospheric pressure is 14.7 PSI and your turbo adds 6 PSI, enter 20.7).
        - Click the "?" button next to this field on the website for help calculating it.
        - Must be at least the atmospheric pressure at your elevation, max 45 PSI.
    Fuel type
        - Choose 91 Octane, 93 Octane or E85.
        - Higher-octane fuel allows more power under boost.
    Boost map
        - Choose how your turbo builds boost across the RPM range: Early Spool, Late Spool, Midrange Taper or Stock.

What Happens After You Click Run Simulation?
- The backend checks that your inputs are within the allowed ranges.
- It runs a 45-second simulation showing different engine states
  (idle, cruise, acceleration, deceleration) with changing RPM, MAP and throttle position values.
- Horsepower and torque are calculated at every step using your chosen boost map and fuel type.
- The website shows a graph with four panels: MAP, RPM, horsepower and torque, and throttle position over time.
- A summary at the top of the graph shows your peak horsepower, peak torque, peak RPM, highest boost and atmospheric pressure.
- Results usually appear in about a second.

**NOTE: The simulation includes random driving, so results change slightly every time you run it, even with the same settings.**

How to run the tests:
- From the Tune-Semester-Project-main folder, run:
    python -m pytest -v
- All 123 tests should pass in about 2 seconds.

Command-line version:
- The simulator can also run without the website:
    cd Tune-Semester-Project-main
    python engine_simulator.py
- It asks for each input in the terminal and saves the graph as engine_simulation.png in the current directory.
- This version does not ask for a fuel type.

**NOTE: The .png will be overwritten every time the command-line version is run. If you wish to save an output, be sure to rename it so that it is preserved.**

Project files:
- Tune-Semester-Project-main/engine_simulator.py - engine simulation, horsepower and torque math, boost and fuel map loading, graphs
- Tune-Semester-Project-main/maps/boost/ - boost map files
- Tune-Semester-Project-main/maps/fuel/ - fuel map files
- Tune-Semester-Project-main/tests/ - automated tests
- backend/main.py - FastAPI server and input checks
- backend/simulation_adapter.py - connects the server to the engine simulator
- frontend/src/App.jsx - the website: disclaimer, input form and results
- start-dev.bat - starts the backend and website on Windows

Disclaimer:
- This software does NOT guarantee 100% accuracy or safety of its calculations or results.
- Verify all results before making changes to your vehicle. All use of this software is at your own risk.

License:
- Apache License 2.0. See the LICENSE file.