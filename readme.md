# FLIR Lepton Thermal Camera – Windows Setup & Usage

This project captures thermal images from a **FLIR Lepton camera** and saves both the **raw 16-bit thermal image** and a **Celsius-converted image** into the `thermal-images` folder.

---

## Running the Program

1. Open Command Prompt
2. Navigate to the project folder

```bash
    cd C:\flir-lepton-thermal-camera-master
```

3. Run the main.py
 
```bash
    python main.py
```
4. After running, you will find:
    * Raw thermal images 
    * Celsius images
   
stored inside the thermal-images/ directory

## Setting Up on a New Windows Laptop

Follow these steps if running the program on a fresh environment.

1. Install Python 3.12

* Download the Windows installer for Python 3.12.x here:  https://www.python.org/downloads/windows/

* Run the installer and follow the prompts.
* Make sure "Add Python to PATH" is selected.

2. Verify & Add Python to System PATH

If Python is not recognized, manually add these paths to system variables:

* Open Edit the system environment variables.
* Click Environment Variables.
* Under System variables, select Path → Edit.
* Click New and add the paths below.
* Save and close.
```aiignore
C:\Users\<yourusername>\AppData\Local\Programs\Python\Python312
C:\Users\<yourusername>\AppData\Local\Programs\Python\Python312\Scripts
```
3. Install pip

* Goto https://bootstrap.pypa.io/get-pip.py and save get-pip.py in a directory.
* Open Command Prompt and navigate to the downloaded folder and enter following command.
```bash
    python get-pip.py
```

4. Install openCV

```bash
    pip install opencv-python==4.12.0.88
```
or

Install dependencies from requirements.txt
```bash
    pip install -r requirements.txt
```