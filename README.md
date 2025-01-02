# ID1214Project

two files included in the project:

- project.ipynb : To train and export a model
- interface.py : To interact with the model


## Howto use
Install all required packages in requirements.txt
Run the project.ipynb before the interface.py as the former is needed to create and save the model to a file for use in the latter.

### project.ipynb - to get a model file:
1. Run all cells before CREATE MODEL (as this section only contains parameter optimazition which is already done and takes a lot of time to run)
2. Run the cells in SAVE THE MODEL as well as first cell in EXPORT THE MODEL (this is needed to export the model into a file for the interface.py)

### interface.py 
#### Via gui
1. Run the file with a model-multioutput.model file in the same directory.
2. Use the gui to input data to the model, then select submit to process the data.
(can select multiple in all 3 listboxes, inputfields accept only numerical values)

#### If no gui (cli)
1. If the tkinter python package is not installed the gui will not work in this case use no-gui as an argument when starting the file.
2. Use the help command to get a list of all commands.
3. Use the data command to start inputting data.
4. When all data has been inputted it will be processed and the results will be printed.