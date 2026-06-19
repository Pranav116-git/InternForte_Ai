from sklearn.linear_model import LinearRegression
import numpy as np

## Training
def train():
    ## Relationship will follow this equation y=2x+3
    # Data Creation
    x = np.array([[1],[2],[3],[4],[5]]) # 2D array as sklearn expects
    y = np.array([5, 7, 9, 11, 13])
    
    model = LinearRegression()
    model.fit(x, y)
    
    return model