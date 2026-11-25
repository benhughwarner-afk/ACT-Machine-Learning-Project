''' functions that both programs will use go here, i.e. funcs to prepare data
want func(s?) to take images and return a data file spreadsheet style with each row/sample 
being an image, and each column/feature being a respective pixel value. Features Matrix.
'''
import pandas as pd
import numpy as np
import os
from PIL import Image

# want a function that takes images and converts to 1d array

def imagestoDF(images): # array of images, where each image is itself a 2d array of greyscale pixel vals
    # images should be from imagesAndLabels func
    image_arrays = [img.flatten() for img in images] #convert each image to 1d array 
    df = pd.DataFrame(image_arrays)
    return df #df is as good as any format for this methinks



#want a function that returns an array of all the images in the data folder, and their labels (1d array)

def imagesAndLabels(dataFolder):
  images = []  #set up empty list for images(2d array) and labels
  labels = []
  for label in os.listdir(dataFolder):
    labelFolder = os.path.join(dataFolder,label)
    for imageFile in os.listdir(labelFolder): # for each label(folder, galaxy/star) and each image:
          imgPath = os.path.join(labelFolder,imageFile)
          img = Image.open(imgPath).convert('L') # convert to grayscale
          images.append(np.array(img))# then convert to 2d array and append to list
          labels.append(label)
  return images, labels 



