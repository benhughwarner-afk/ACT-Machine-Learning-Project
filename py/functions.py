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
    #convert each image to 1d array 
    image_arrays = [img.flatten() for img in images]
    df = pd.DataFrame(image_arrays)
    return df # is DataFrame what I want for this?

# want to read the images from the data folder, and return a list of images (2d arrays) and their labels (1d array)
#def read_images_and_labels(data_folder):










#want a function that returns an array of all the images in the data folder, and their labels (1d array)

def imagesAndLabels(dataFolder):
  images = []
  labels = []
  for label in os.listdir(dataFolder):
    labelFolder = os.path.join(dataFolder,label)
    for imageFile in os.path.join(labelFolder):
          imgPath = os.path.join(labelFolder,imageFile)
          img = Image.open(imgPath).convert('L')
          images.append(np.array(img))
          labels.append(label)
  return images, labels
