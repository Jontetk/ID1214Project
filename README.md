# ID1214Project


model.model - single output for player count

model-multioutput.model: multiple , includes scaler as second val


" GET THE MODEL AND SCALER"
with open("model-multioutput.model","rb") as readmodfile:
    readmodel,scaler = pickle.load(readmodfile)