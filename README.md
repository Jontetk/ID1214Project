# ID1214Project


model - single output for player count

model-multioutput: multiple , includes scaler as second val


" GET THE MODEL AND SCALER"
with open("model-multioutput","rb") as readmodfile:
    readmodel,scaler = pickle.load(readmodfile)